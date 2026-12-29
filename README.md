# Tenda BE12 Pro 固件

每月 1 日 UTC 02:17 检查 chasey-dev 的 `25.12-dev-wifi7` 分支。没有新提交时跳过。新提交先编 NOPROXY，验证机型、BTF 和闭源 Wi-Fi 7后再编其余版本，全部通过才放到本仓库 Releases。

- 版本：NOPROXY、HONK、PW&猫咪、DAED。
- Actions 使用只读部署密钥读取私有预编译依赖仓库，解包前校验 SHA-256。
- 手动运行时可选 `first_only`，仅试编首版并保留 Actions 产物。
- 镜像校验覆盖腾达内核头及原内核分区大小。
