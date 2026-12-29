import hashlib
import pathlib
import struct
import shutil
import subprocess
import sys
import tarfile
import tempfile
import zlib

initramfs, upgrade = map(pathlib.Path, sys.argv[1:3])
variant = sys.argv[3]
required = {"kmod-mt7992", "kmod-mt_wifi7", "luci-app-mtwifi-cfg", *sys.argv[4:]}
if str(initramfs) != "-":
    with initramfs.open("rb") as image:
        magic, size = struct.unpack(">II", image.read(8))
        if magic != 0xD00DFEED or size > initramfs.stat().st_size:
            raise SystemExit("Invalid BE12 Pro initramfs FIT")

with tarfile.open(upgrade) as image:
    prefix = "sysupgrade-tenda_be12-pro/"
    control = image.extractfile(prefix + "CONTROL").read()
    if b"BOARD=tenda_be12-pro" not in control.splitlines():
        raise SystemExit("Unexpected sysupgrade device")
    kernel = image.extractfile(prefix + "kernel").read()
    if len(kernel) > 0x600000 or kernel[:8] != b"God1\0\0\0\0":
        raise SystemExit("Tenda kernel header or 6 MiB partition limit failed")
    crc, size = struct.unpack("<II", kernel[8:16])
    if size != len(kernel) - 16 or crc != zlib.crc32(kernel[16:]):
        raise SystemExit("Tenda kernel header checksum does not match payload")
    root = image.getmember(prefix + "root")
    if root.size >= 0x5A00000 or image.extractfile(root).read(4) != b"hsqs":
        raise SystemExit("Invalid squashfs or UBI partition limit exceeded")

    with tempfile.NamedTemporaryFile() as filesystem:
        shutil.copyfileobj(image.extractfile(root), filesystem)
        filesystem.flush()
        installed = subprocess.check_output(
            ["unsquashfs", "-cat", filesystem.name, "lib/apk/db/installed"],
            text=True,
        )
        prebuilt_cores = {
            "HONK": ("honk", "honk-core"),
            "DAED": ("daed", "daed"),
        }
        if variant in prebuilt_cores:
            package, binary = prebuilt_cores[variant]
            upstream = pathlib.Path(f"reference/unpacked-{package}/usr/bin/{binary}")
            embedded = subprocess.check_output(
                ["unsquashfs", "-cat", filesystem.name, f"usr/bin/{binary}"]
            )
            if hashlib.sha256(embedded).digest() != hashlib.sha256(upstream.read_bytes()).digest():
                raise SystemExit(f"Embedded {binary} differs from the GitHub prebuilt APK")

packages = {line[2:] for line in installed.splitlines() if line.startswith("P:")}
if missing := required - packages:
    raise SystemExit(f"Required packages missing from image: {sorted(missing)}")
exclusive = {
    "HONK": {"honk", "luci-app-honk"},
    "PW": {"luci-app-passwall", "luci-app-passwall2", "luci-i18n-passwall-zh-cn", "sing-box"},
    "OPENCLASH": {"luci-app-openclash", "openclash-meta-core"},
    "DAED": {"dae", "daed", "luci-app-daed", "luci-app-daede", "daed-geoip", "daed-geosite"},
}
unexpected = packages & set.union(*(items for key, items in exclusive.items() if key != variant))
if unexpected:
    raise SystemExit(f"Unexpected packages in {variant}: {sorted(unexpected)}")
