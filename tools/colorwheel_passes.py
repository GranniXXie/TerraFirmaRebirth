"""Build Colorwheel passes from the pack owner's two local Wildfire inputs.

No vendor programs are shipped in the repository. Keep upstream terrain BRDF,
fog, material selection, shadows and per-dimension options. The added passes
use the Flywheel material fragment hook for light, tint, AO, overlay and cutout.
Interface: https://djefrey.github.io/colorwheel/guides/adapt-your-shaderpack/1_programs/
"""
from __future__ import annotations
import re


def once(s: str, old: str, new: str) -> str:
    if s.count(old) != 1:
        raise ValueError(f"Unexpected shader input around {old!r}")
    return s.replace(old, new)


def hook(sample: str, output: str) -> str:
    return f"""vec4 tfcrSample = {sample};
    vec2 tfcrLight;
    float tfcrOcclusion;
    vec4 tfcrOverlay;
    clrwl_computeFragment(tfcrSample, {output}, tfcrLight, tfcrOcclusion, tfcrOverlay);
    {output}.rgb = mix({output}.rgb, tfcrOverlay.rgb, tfcrOverlay.a);"""


def make_lite(source: str, shadow: bool) -> str:
    if shadow:
        return once(source, "vec4 block_color = texture2D(tex, texcoord);",
                    "vec4 block_color;\n    " + hook("texture2D(tex, texcoord)", "block_color"))
    # MakeUp computes its lighting from the incoming lightmap in the vertex
    # stage. Pass through additional local light emitted by a Flywheel material.
    source = once(source, "vec4 block_color = texture2D(tex, texcoord) * tint_color;",
                  "vec4 block_color;\n    " + hook("texture2D(tex, texcoord)", "block_color"))
    source = once(source, "varying vec4 tint_color;",
                  "varying vec4 tint_color;\nvarying vec2 tfcrVertexLight;")
    return once(source, "vec3 final_candle_color = candle_color;",
                """float tfcrGlow = max(0.0, tfcrLight.x - tfcrVertexLight.x);
    vec3 final_candle_color = candle_color + tfcrGlow * vec3(0.97, 0.86, 0.74);""")


def make_rich(source: str, shadow: bool) -> str:
    if shadow:
        source = once(source, "vec4 color1 = texture2DLod(tex, texCoord, 0);",
                      "vec4 color1;\n    " + hook("texture2DLod(tex, texCoord, 0)", "color1"))
        return source.replace("color1.rgb *= glColor.rgb;", "// Tint supplied by Flywheel.")
    # Preserve the pack's un-tinted albedo in colorP for material detection.
    source = once(source, "color.rgb *= glColor.rgb;", hook("color", "color"))
    source = once(source, "vec2 lmCoordM = lmCoord;", "vec2 lmCoordM = tfcrLight;")
    source = once(source, "if (color.a <= 0.00001) discard;", "// Cutout follows the Flywheel material.")
    return source


def install(files: dict[str, bytes], rich: bool) -> None:
    def read(p: str) -> str:
        return files["shaders/" + p].decode("utf-8-sig").replace("\r\n", "\n")

    def add(p: str, code: str) -> None:
        path = "shaders/" + p
        if path in files:
            raise ValueError("Duplicate Colorwheel program " + path)
        files[path] = code.encode("utf-8")

    dims = ("world0/", "world-1/", "world1/")
    if not rich:
        dims += ("",)
    for shadow in (False, True):
        original = "shadow" if shadow else "gbuffers_terrain"
        stage = "clrwl_shadow" if shadow else "clrwl_gbuffers"
        if rich:
            shared = "program/" + original + ".glsl"
            add("tfcr/" + stage + ".glsl", make_rich(read(shared), shadow))
        else:
            name = "shadow" if shadow else "solid_blocks"
            shared = "common/" + name + "_fragment.glsl"
            add("tfcr/" + stage + ".glsl", make_lite(read(shared), shadow))
            if not shadow:
                vertex = read("common/solid_blocks_vertex.glsl")
                vertex = once(vertex, "varying vec4 tint_color;",
                              "varying vec4 tint_color;\nvarying vec2 tfcrVertexLight;")
                vertex = once(vertex, '#include "/src/basiccoords_vertex.glsl"',
                              '#include "/src/basiccoords_vertex.glsl"\n    tfcrVertexLight = lmcoord;')
                add("tfcr/gbuffers_vertex.glsl", vertex)
        for dim in dims:
            if not rich and shadow and dim == "world-1/":
                continue
            for ext in (".fsh", ".vsh"):
                code = read(dim + original + ext)
                code, count = re.subn(r"^#version (120|130)\b", "#version 330 compatibility", code)
                if count != 1:
                    raise ValueError("Unrecognised wrapper " + dim + original + ext)
                if ext == ".fsh":
                    code = once(code, "/" + shared, "/tfcr/" + stage + ".glsl")
                elif not rich and not shadow:
                    code = once(code, "/common/solid_blocks_vertex.glsl", "/tfcr/gbuffers_vertex.glsl")
                add(dim + stage + ext, code)
