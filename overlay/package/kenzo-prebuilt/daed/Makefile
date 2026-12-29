include $(TOPDIR)/rules.mk

PKG_NAME:=daed
PKG_VERSION:=2026.12.15
PKG_RELEASE:=1
PKG_BUILD_DEPENDS:=apk/host
PKGARCH:=aarch64_cortex-a53
PREBUILT_KENZO_APK:=$(TOPDIR)/reference/prebuilt-apk/daed-2026.12.15-r1-aarch64_cortex-a53.apk

include $(INCLUDE_DIR)/package.mk

define Package/daed
  SECTION:=net
  CATEGORY:=Network
  TITLE:=Prebuilt daed from kenzok8
  DEPENDS:=@TARGET_mediatek_filogic +ca-bundle +kmod-sched-bpf +kmod-sched-core +kmod-veth +v2ray-geoip +v2ray-geosite
endef

define Build/Compile
endef

define Package/daed/install
	$(STAGING_DIR_HOST)/bin/apk extract --allow-untrusted --destination $(1) "$(PREBUILT_KENZO_APK)"
endef

$(eval $(call BuildPackage,daed))
