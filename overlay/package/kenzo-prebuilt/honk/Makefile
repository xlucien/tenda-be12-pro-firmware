include $(TOPDIR)/rules.mk

PKG_NAME:=honk
PKG_VERSION:=2026.12.24
PKG_RELEASE:=1
PKG_BUILD_DEPENDS:=apk/host
PKGARCH:=aarch64_cortex-a53
PREBUILT_KENZO_APK:=$(TOPDIR)/reference/prebuilt-apk/honk-2026.12.24-r1-aarch64_cortex-a53.apk

include $(INCLUDE_DIR)/package.mk

define Package/honk
  SECTION:=net
  CATEGORY:=Network
  TITLE:=Prebuilt honk from kenzok8
  DEPENDS:=@TARGET_mediatek_filogic +ca-bundle +coreutils-stat +ip-full +jshn +jsonfilter +kmod-nft-queue +kmod-sched-bpf +kmod-sched-core +kmod-veth +sqlite3-cli +ubus +usign +v2ray-geoip +v2ray-geosite
endef

define Build/Compile
endef

define Package/honk/install
	$(STAGING_DIR_HOST)/bin/apk extract --allow-untrusted --destination $(1) "$(PREBUILT_KENZO_APK)"
endef

$(eval $(call BuildPackage,honk))
