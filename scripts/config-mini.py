from pathlib import Path
import re

source = Path("defconfig/low-mem-512m/mt7987-mt7992-be7200.config").read_text()
device = "tenda_be12-pro"
options = {
    "KERNEL_DEBUG_INFO": "y",
    "KERNEL_DEBUG_INFO_BTF": "y",
    "KERNEL_DEBUG_INFO_BTF_MODULES": "y",
    "KERNEL_MODULE_ALLOW_BTF_MISMATCH": "y",
    "KERNEL_DEBUG_INFO_REDUCED": None,
    "TARGET_ROOTFS_INITRAMFS": None,
    "PACKAGE_kmod-nft-queue": "y",
    "PACKAGE_kmod-sched-bpf": "y",
    "PACKAGE_kmod-veth": "y",
}
lines = []
for line in source.splitlines():
    key = re.match(r"^(?:# )?CONFIG_([^= ]+)", line)
    if key and key[1] in options:
        continue
    if re.match(r"^CONFIG_TARGET_DEVICE(?:_PACKAGES)?_mediatek_filogic_DEVICE_", line) and f"_DEVICE_{device}=" not in line:
        continue
    lines.append(line)
assert f"CONFIG_TARGET_DEVICE_mediatek_filogic_DEVICE_{device}=y" in lines
for key,value in options.items():
    lines.append(f"CONFIG_{key}={value}" if value else f"# CONFIG_{key} is not set")
Path(".config").write_text("\n".join(lines) + "\n")
