# TFCR2 1.1.0 · tfcr211 的 60 项更新

2026-12-23　·　Minecraft 1.21.1　·　NeoForge 21.1.268　·　静态检查完成，用户确认可正常进入游戏。

在原 256 个顶层 JAR 中替换 60 个，保留 196 个，新增 3 个前置。现有 259 个。另 46 项候选未更新。保留 WATUT、CoroUtil 和模拟铁道，此批更新时 Voxy 总开关关闭，随后已[单独改回默认开启](1.1.0-instance.md)。未修改官服包、任务书、手杖或存档。

[更新前备份](../instance-backups/before-tfcr211-60-20261223-1438/)含原模组、配置、脚本、存档、地图和日志。目录附更新前的文件哈希和更新后的模组哈希，便于逐项回退。

## 检查与复测

- 63 个新文件已与来源 SHA-1 对照，并通过 JAR 完整性检查。当前 259 个文件按 SHA-256 检查通过。
- 复查 NeoForge 依赖范围及内嵌模组，未发现新增的不满足项。Fabric 桥接、Mixin 和脚本兼容性仍需启动验证。
- 首轮建议先看能否进世界，再打开任务书及 JEI 加热工作盆配方，转动机械并观察渲染。后续复测背包、FTB 组队、载具供油和蓝图。
- 本次仅更新客户端。Sable CleanUp 0.4.0 与旧版联机协议不兼容，官服仍维持原版。

## 新增前置

| 文件 | 需要它的更新 |
| --- | --- |
| [titamlib-neoforge-1.21.1-1.0.4.jar](https://www.curseforge.com/minecraft/mc-mods/titam-library/files/10400882) | 航空学饰品兼容 |
| [hpslib-1.21.1-neoforge-1.8.0.jar](https://www.curseforge.com/minecraft/mc-mods/hpslib/files/10366370) | FTB Quest Enhance |
| [mezz_config-1.21.1-neoforge-0.7.6-standalone.jar](https://modrinth.com/mod/mezzconfig/version/SRjy4ICI) | JEI |

## 替换清单

按勾选顺序排列，版本以文件名为准。AFC 2.1.4 的内部版本字段沿用了旧值。

| 序号 | 更新前 | 更新后 |
| --- | --- | --- |
| 1 | createbetterfps-1.21.1-1.1.4.jar | [createbetterfps-1.21.1-1.1.6.jar](https://modrinth.com/mod/lMYIHZNH/version/Ky9tEdcm) |
| 2 | afc-2.1.3-1.21.1.jar | [afc-2.1.4-1.21.1.jar](https://modrinth.com/mod/9q4wtMjp/version/Q6lBVXm5) |
| 3 | aeronautical_diesel-1.1.0.jar | [aeronautical_diesel-1.2.1.jar](https://www.curseforge.com/minecraft/mc-mods/aeronautical-diesel/files/10542003) |
| 4 | copycats-3.0.8+mc.1.21.1-neoforge.jar | [copycats-3.0.11+mc.1.21.1-neoforge.jar](https://modrinth.com/mod/UT2M39wf/version/zLlVJXf0) |
| 5 | cuisinedelight-1.2.10.jar | [cuisinedelight-1.2.11.jar](https://www.curseforge.com/minecraft/mc-mods/cuisine-delight/files/10157603) |
| 6 | e33chat-NeoForge-1.21.1-2.4.0.jar | [e33chat-NeoForge-1.21.1-2.4.17.jar](https://modrinth.com/mod/onBSJreQ/version/pQFJf3Q1) |
| 7 | liubai-1.0.1-1.21.1.jar | [liubai-neoforge-1.21.1-1.0.3.jar](https://modrinth.com/mod/voXIyNEn/version/iLALqMLc) |
| 8 | baguettelib-1.21.1-NeoForge-2.0.3.jar | [baguettelib-1.21.1-NeoForge-2.0.9.jar](https://modrinth.com/mod/OfKzpbRU/version/uo6luGMV) |
| 9 | cc-tweaked-1.21.1-forge-1.120.2.jar | [cc-tweaked-1.21.1-forge-1.122.0.jar](https://modrinth.com/mod/gu7yAYhd/version/2jhB1Ii4) |
| 10 | collective-1.21.1-8.39.jar | [collective-1.21.1-9.7.jar](https://modrinth.com/mod/e0M1UDsY/version/U8IXsFNj) |
| 11 | colorwheel-neoforge-1.2.9+mc1.21.1.jar | [colorwheel-neoforge-1.3.3+mc1.21.1.jar](https://modrinth.com/mod/BzHgFoGz/version/jDPIQMH7) |
| 12 | corpse-neoforge-1.21.1-1.1.13.jar | [corpse-neoforge-1.21.1-1.1.22.jar](https://www.curseforge.com/minecraft/mc-mods/corpse/files/9289316) |
| 13 | corpsecurioscompat-1.21.1-NeoForge-4.0.1.jar | [corpsecurioscompat-1.21.1-NeoForge-4.2.1.jar](https://modrinth.com/mod/pJGcKPh1/version/hTWoiitP) |
| 14 | createaeronauticscurios-neoforge-1.21.1-2.2.jar | [createaeronauticscurios-neoforge-1.21.1-2.4.jar](https://www.curseforge.com/minecraft/mc-mods/create-aeronautics-x-curios-api-compat/files/10353413) |
| 15 | weight-1.2.0.jar | [weight-1.2.1.jar](https://modrinth.com/mod/XVgQexgC/version/A51l585y) |
| 16 | aeroworks-1.4.2.jar | [aeroworks-1.5.0.jar](https://www.curseforge.com/minecraft/mc-mods/create-aeroworks/files/8743051) |
| 17 | create_connected-1.3.2-mc1.21.1.jar | [create_connected-1.3.4-mc1.21.1.jar](https://modrinth.com/mod/Vg5TIO6d/version/nu0SRAzo) |
| 18 | CreateFastSchematicCannon-1.4.1-neoforge-1.21.1.jar | [CreateFastSchematicCannon-2.6.3-neoforge-1.21.1.jar](https://modrinth.com/mod/DebMSCVn/version/tzDRdHwO) |
| 19 | createliquidfuel-2.1.1-1.21.1.jar | [createliquidfuel-3.0.0-1.21.1.jar](https://www.curseforge.com/minecraft/mc-mods/create-liquid-fuel/files/8812977) |
| 20 | createschematicchecker-2.27.45-6.0-neoforge-1.21.1.jar | [createschematicchecker-3.34.78-6.0-neoforge-1.21.1.jar](https://modrinth.com/mod/ULzrAD1U/version/65U6agwm) |
| 21 | CreativeCore_NEOFORGE_v2.13.41_mc1.21.1.jar | [CreativeCore_NEOFORGE_v2.13.59_mc1.21.1.jar](https://modrinth.com/mod/OsZiaDHq/version/Z1K0Wxbf) |
| 22 | cuisinetfc-1.4.1-1.21.1.jar | [cuisinetfc-1.4.2-1.21.1.jar](https://www.curseforge.com/minecraft/mc-mods/cuisine-tfc/files/8849638) |
| 23 | curios-neoforge-9.5.1+1.21.1.jar | [curios-neoforge-9.6.1+1.21.1.jar](https://modrinth.com/mod/vvuO3ImH/version/8lywiRts) |
| 24 | drivebywire-typewriter-1.1.0-beta.2.jar | [drivebywire-typewriter-1.2.0.jar](https://modrinth.com/mod/lDYpnxit/version/Zu7emlh1) |
| 25 | FarmersDelight-1.21.1-1.3.2.jar | [FarmersDelight-1.21.1-1.3.4.jar](https://modrinth.com/mod/R2OftAxM/version/XTVZDOol) |
| 26 | forgified-fabric-api-0.116.15+2.3.2+1.21.1.jar | [forgified-fabric-api-0.116.15+2.3.6+1.21.1.jar](https://www.curseforge.com/minecraft/mc-mods/forgified-fabric-api/files/9195559) |
| 27 | ftb-chunks-neoforge-2101.1.21.jar | [ftb-chunks-neoforge-2101.1.25.jar](https://www.curseforge.com/minecraft/mc-mods/ftb-chunks-forge/files/10122163) |
| 28 | ftb-filter-system-neoforge-21.1.4.jar | [ftb-filter-system-neoforge-21.1.5.jar](https://www.curseforge.com/minecraft/mc-mods/ftb-filter-system/files/9698388) |
| 29 | ftb-library-neoforge-2101.1.35.jar | [ftb-library-neoforge-2101.1.41.jar](https://www.curseforge.com/minecraft/mc-mods/ftb-library-forge/files/10116940) |
| 30 | quest_enhance-1.21.1-neoforge-3.3.jar | [quest_enhance-1.21.1-neoforge-3.21.jar](https://www.curseforge.com/minecraft/mc-mods/quest-enhance/files/10184002) |
| 31 | ftb-quests-neoforge-2101.1.30.jar | [ftb-quests-neoforge-2101.1.42.jar](https://www.curseforge.com/minecraft/mc-mods/ftb-quests-forge/files/10412788) |
| 32 | ftb-teams-neoforge-2101.1.10.jar | [ftb-teams-neoforge-2101.1.12.jar](https://www.curseforge.com/minecraft/mc-mods/ftb-teams-forge/files/9434081) |
| 33 | ftb-xmod-compat-neoforge-21.1.10.jar | [ftb-xmod-compat-neoforge-21.1.15.jar](https://www.curseforge.com/minecraft/mc-mods/ftb-xmod-compat/files/10118842) |
| 34 | functionalstorage-1.21.1-1.5.4.jar | [functionalstorage-1.21.1-1.5.8.jar](https://www.curseforge.com/minecraft/mc-mods/functional-storage/files/8459097) |
| 35 | geckolib-neoforge-1.21.1-4.8.3.jar | [geckolib-neoforge-1.21.1-4.9.6.jar](https://modrinth.com/mod/8BmcQJ2H/version/k7D9pAsm) |
| 36 | JadeAddons-1.21.1-NeoForge-6.1.0.jar | [JadeAddons-1.21.1-NeoForge-6.1.2.jar](https://modrinth.com/mod/xuDOzCLy/version/O3F6Dkle) |
| 37 | Jade-1.21.1-NeoForge-15.10.4.jar | [Jade-1.21.1-NeoForge-15.11.0.jar](https://modrinth.com/mod/nvQzSEkH/version/j3kLnyzH) |
| 38 | journeymap-neoforge-1.21.1-6.0.3.jar | [journeymap-neoforge-1.21.1-6.0.11.jar](https://modrinth.com/mod/lfHFW1mp/version/qolm27Hq) |
| 39 | jmi-neoforge-1.21.1-1.9.jar | [jmi-neoforge-1.21.1-1.9.1.jar](https://modrinth.com/mod/M1ZKbfkJ/version/53Z2qzeT) |
| 40 | jmsharedmaps-1.1.3-1.21.1-neoforge.jar | [jmsharedmaps-1.8-1.21.1-neoforge.jar](https://www.curseforge.com/minecraft/mc-mods/journeymap-shared-maps/files/9317655) |
| 41 | jei-1.21.1-neoforge-19.44.0.401.jar | [jei-1.21.1-neoforge-19.76.1.484.jar](https://modrinth.com/mod/u6dRKJwZ/version/Eynzc0hl) |
| 42 | jecharacters-1.21.1-neoforge-4.5.27.jar | [jecharacters-1.21.1-neoforge-5.1.0.jar](https://modrinth.com/mod/I7k4B65h/version/X8F8dTjh) |
| 43 | kubejs-neoforge-2101.7.2-build.368.jar | [kubejs-neoforge-2101.7.2-build.381.jar](https://www.curseforge.com/minecraft/mc-mods/kubejs/files/9396059) |
| 44 | lambdynamiclights-4.8.11+1.21.1.jar | [lambdynamiclights-4.8.12+1.21.1.jar](https://modrinth.com/mod/yBW8D80W/version/bOIG2u1l) |
| 45 | ldlib2-neoforge-1.21.1-2.2.33-all.jar | [ldlib2-neoforge-1.21.1-2.2.52-all.jar](https://modrinth.com/mod/B1CBVXHX/version/KAvbtdoP) |
| 46 | oneenoughitem-neoforge-1.21.1-1.0.8.jar | [OneEnoughItem-neoforge-1.21.1-1.0.10.jar](https://www.curseforge.com/minecraft/mc-mods/one-enough-item/files/9405255) |
| 47 | OELib-neoforge-1.21.1-0.2.3.jar | [oelib-neoforge-1.21.1-0.3.2.jar](https://www.curseforge.com/minecraft/mc-mods/oelib/files/9486535) |
| 48 | PlayerRevive_NEOFORGE_v2.1.2_mc1.21.1.jar | [PlayerRevive_NEOFORGE_v2.1.3_mc1.21.1.jar](https://modrinth.com/mod/ABIMzABM/version/WkALsK2l) |
| 49 | polymorph-neoforge-1.1.0+1.21.1.jar | [polymorph-neoforge-1.2.0+1.21.1.jar](https://modrinth.com/mod/tagwiZkJ/version/9yWvrF5o) |
| 50 | sablecleanup-0.3.0.jar | [Sable_Cleanup_0.4.0.jar](https://modrinth.com/mod/wVnz7KNf/version/jSPWQAww) |
| 51 | sable-dynamic-lights-1.21.1-1.0.0.jar | [sable-dynamic-lights-1.21.1-2.0.1.jar](https://modrinth.com/mod/KKb9KQzX/version/vjb0hAWB) |
| 52 | connector-2.0.0-beta.16+1.21.1-full.jar | [connector-2.0.0-beta.17+1.21.1-full.jar](https://www.curseforge.com/minecraft/mc-mods/sinytra-connector/files/8654089) |
| 53 | sophisticatedbackpacks-1.21.1-3.25.74.2043.jar | [sophisticatedbackpacks-1.21.1-3.26.27.2292.jar](https://www.curseforge.com/minecraft/mc-mods/sophisticated-backpacks/files/10219337) |
| 54 | sophisticatedcore-1.21.1-1.4.81.2206.jar | [sophisticatedcore-1.21.1-1.5.52.2544.jar](https://www.curseforge.com/minecraft/mc-mods/sophisticated-core/files/10466963) |
| 55 | tfc_cloche-1.1.30.jar | [tfc_cloche-1.1.31.jar](https://www.curseforge.com/minecraft/mc-mods/terrafirmacraft-immersive-gardening/files/8856066) |
| 56 | TFC-Real-World-NeoForge-1.21.1-4.0.6.jar | [TFC-Real-World-NeoForge-1.21.1-4.2.3.jar](https://modrinth.com/mod/347cQKLJ/version/LWkWg2Yq) |
| 57 | tfctrough-1.4.jar | [tfctrough-1.5.jar](https://www.curseforge.com/minecraft/mc-mods/tfctrough/files/10059784) |
| 58 | titanium-1.21-4.0.45.jar | [titanium-1.21-4.0.57.jar](https://modrinth.com/mod/1Ro7m06l/version/fsFYHbBa) |
| 59 | Waterflasks-1.21.1-4.0.1-beta.jar | [Waterflasks-1.21.1-4.0.2.jar](https://www.curseforge.com/minecraft/mc-mods/water-flasks/files/9885618) |
| 60 | worldborder-1.21.1-4.8.jar | [worldborder-1.21.1-6.0.jar](https://modrinth.com/mod/nN96GjON/version/R3jNUpbW) |
