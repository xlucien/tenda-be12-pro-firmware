import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import zipfile

variant = sys.argv[1]
image, = Path("bin/targets/mediatek/filogic").glob("*tenda_be12-pro*-squashfs-sysupgrade.bin")
vmlinux, = Path("build_dir").glob("target-*/linux-mediatek_filogic/linux-*/vmlinux")
assert re.search(r"\s\.BTF\s", subprocess.check_output(["readelf", "-SW", vmlinux], text=True))
groups = {
    "MINI": ("MINI", []),
    "NOPROXY": ("noproxy", []),
    "HONK": ("HONK", ["honk", "luci-app-honk"]),
    "DAED": ("DAED", ["daed", "luci-app-daede"]),
    "PW": ("PW", ["luci-app-passwall", "luci-i18n-passwall-zh-cn", "sing-box"]),
    "OPENCLASH": ("OPENCLASH", ["luci-app-openclash", "openclash-meta-core"]),
}
label, packages = groups[variant]
if variant != "MINI":
    packages = ["luci-app-store", *packages]
if variant in {"MINI", "NOPROXY"}:
    packages.extend(("kmod-nft-queue", "kmod-sched-bpf", "kmod-veth"))
subprocess.run([sys.executable, str(Path(__file__).with_name("verify-be12.py")), "-", str(image), label, *packages], check=True)
with tarfile.open(image) as archive, tempfile.NamedTemporaryFile() as filesystem:
    with archive.extractfile("sysupgrade-tenda_be12-pro/root") as root:
        shutil.copyfileobj(root, filesystem)
    filesystem.flush()
    db = subprocess.check_output(["unsquashfs", "-cat", filesystem.name, "lib/apk/db/installed"], text=True)
entries = dict(re.findall(r"^P:(.+)\nV:(.+)$", db, re.M))
if variant == "MINI":
    assert not {"luci-app-store", "taskd", "luci-lib-taskd", "luci-lib-xterm"} & entries.keys()
kernel = entries["kernel"].split("~", 1)[0].split("-", 1)[0]
assert vmlinux.parent.name == f"linux-{kernel}" and re.fullmatch(r"6\.12\.\d+", kernel)
prefix = f'ImmortalWrt-25.12-BE12Pro-{variant}-{os.environ["TR3000_STAMP"]}'
output = Path(os.environ["TR3000_OUTPUT"])
with zipfile.ZipFile(output / f"{prefix}.zip", "w", zipfile.ZIP_DEFLATED, compresslevel=5) as archive:
    archive.write(image, f"{prefix}-squashfs-sysupgrade.bin")
    archive.writestr(f"{prefix}.manifest", "".join(f"{key} - {value}\n" for key, value in sorted(entries.items())))
with zipfile.ZipFile(output / f"{prefix}.zip") as archive:
    assert archive.testzip() is None
(output / f'kernel-{os.environ["PROFILE"]}.txt').write_text(kernel + "\n")
print(f"{prefix}.zip {hashlib.sha256(image.read_bytes()).hexdigest()}")
