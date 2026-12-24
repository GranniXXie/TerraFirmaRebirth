# Logging and error-count snapshot

```json
{
  "latest_log_lines": 381115,
  "region_point_log_lines": 368787,
  "tag_failure_log_lines": 32,
  "recipe_error_log_lines": 30
}
```

Region$Point sample:

```text
[2312月2026 18:04:37.855] [Server thread/INFO] [net.dries007.tfc.world.region.Region$Point/]: canceled land at point: 154 -194 0.0
[2312月2026 18:04:37.855] [Server thread/INFO] [net.dries007.tfc.world.region.Region$Point/]: canceled land at point: 155 -194 0.0
[2312月2026 18:04:37.855] [Server thread/INFO] [net.dries007.tfc.world.region.Region$Point/]: canceled land at point: 156 -194 0.0
[2312月2026 18:04:37.855] [Server thread/INFO] [net.dries007.tfc.world.region.Region$Point/]: canceled land at point: 152 -193 0.0
[2312月2026 18:04:37.855] [Server thread/INFO] [net.dries007.tfc.world.region.Region$Point/]: canceled land at point: 153 -193 0.0
[2312月2026 18:04:37.855] [Server thread/INFO] [net.dries007.tfc.world.region.Region$Point/]: canceled land at point: 154 -193 0.0
[2312月2026 18:04:37.855] [Server thread/INFO] [net.dries007.tfc.world.region.Region$Point/]: canceled land at point: 155 -193 0.0
[2312月2026 18:04:37.855] [Server thread/INFO] [net.dries007.tfc.world.region.Region$Point/]: canceled land at point: 156 -193 0.0
[2312月2026 18:04:37.855] [Server thread/INFO] [net.dries007.tfc.world.region.Region$Point/]: canceled land at point: 157 -193 0.0
[2312月2026 18:04:37.855] [Server thread/INFO] [net.dries007.tfc.world.region.Region$Point/]: canceled land at point: 150 -192 0.0
[2312月2026 18:04:37.855] [Server thread/INFO] [net.dries007.tfc.world.region.Region$Point/]: canceled land at point: 151 -192 0.0
[2312月2026 18:04:37.855] [Server thread/INFO] [net.dries007.tfc.world.region.Region$Point/]: canceled land at point: 152 -192 0.0
```

The version JSON logging section currently specifies the shared Mojang log configuration through `logging.client.argument = -Dlog4j.configurationFile=${path}`. Therefore, adding a random root `log4j2.xml` is not assumed to take effect. A repo-only change must document how its log4j configuration becomes active, or use a mechanism that does not rely on an unreferenced file.

Version JSON logging property:

```json
{
  "client": {
    "argument": "-Dlog4j.configurationFile=${path}",
    "file": {
      "id": "client-1.12.xml",
      "sha1": "bd65e7d2e3c237be76cfbef4c2405033d7f91521",
      "size": 888,
      "url": "https://piston-data.mojang.com/v1/objects/bd65e7d2e3c237be76cfbef4c2405033d7f91521/client-1.12.xml"
    },
    "type": "log4j2-xml"
  }
}
```
