#!/usr/bin/env bash
set -euo pipefail
project=$(pwd)
export FORCE_UNSAFE_CONFIGURE=1
export TR3000_OUTPUT="$project/output"
export TR3000_STAMP="$STAMP"
mkdir -p "$TR3000_OUTPUT"
git init openwrt
cd openwrt
git remote add upstream https://github.com/chasey-dev/immortalwrt-mt798x-rebase.git
git fetch --depth 1 upstream "$SOURCE"
git checkout --detach FETCH_HEAD
[[ $(git rev-parse HEAD) == "$SOURCE" ]]
git apply --check "$project/compat.patch"
git apply "$project/compat.patch"
if [[ "$VARIANT" != MINI ]]; then
  cp -a "$project/overlay/." .
  mkdir -p reference
  tar -xzf "$RUNNER_TEMP/be12-pro-prebuilt.tar.gz" -C reference
  if [[ "$VARIANT" == OPENCLASH ]]; then cp "$RUNNER_TEMP/openclash-meta-arm64.tar.gz" reference/; fi
fi
cp "$project/configs/feeds.conf" feeds.conf
./scripts/feeds update -a
./scripts/feeds install -a
for path in package/feeds/*/{dnsdist,luci-app-weechat,snort3,knot-resolver,openappid}; do
  if [[ -L "$path" ]]; then rm -- "$path"; fi
done
if [[ "$VARIANT" != MINI ]]; then
  names=(luci-app-store luci-lib-taskd luci-lib-xterm taskd luci-app-passwall luci-app-openclash luci-app-daed daed ruby yaml unzip sing-box chinadns-ng dns2socks ipt2socks tcping microsocks lyaml libyaml)
  for name in "${names[@]}"; do
    for path in package/feeds/*/"$name"; do
      if [[ -L "$path" ]]; then rm -- "$path"; fi
    done
  done
  cp "$project/configs/$FIRMWARE_PROFILE.config" .config
else
  python3 "$project/scripts/config-mini.py"
fi
echo 'Requested target:'
grep -E '^CONFIG_TARGET_(mediatek|MULTI_PROFILE|DEVICE_mediatek|PROFILE)' .config || true
make defconfig
echo 'Resolved target:'
grep -E '^CONFIG_TARGET_(BOARD|SUBTARGET|mediatek|MULTI_PROFILE|DEVICE_mediatek|PROFILE)' .config || true
echo 'Device symbol in generated target metadata:'
grep -m5 -F '_DEVICE_tenda_be12-pro' tmp/.config-target.in || true
grep -Fx CONFIG_KERNEL_DEBUG_INFO_BTF=y .config
grep -Fx CONFIG_TARGET_DEVICE_mediatek_filogic_DEVICE_tenda_be12-pro=y .config
grep -Fx CONFIG_PACKAGE_kmod-mt_wifi7=y .config
make -j"$(nproc)"
PROFILE="$FIRMWARE_PROFILE" python3 "$project/scripts/package-be12.py" "$VARIANT"
