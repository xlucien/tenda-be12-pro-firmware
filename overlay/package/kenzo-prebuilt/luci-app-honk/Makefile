include $(TOPDIR)/rules.mk

PKG_NAME:=luci-app-honk
PKG_VERSION:=2026.12.24.1
PKG_RELEASE:=1
PKG_BUILD_DEPENDS:=apk/host
PKGARCH:=all
PREBUILT_KENZO_APK:=$(TOPDIR)/reference/prebuilt-apk/luci-app-honk-2026.12.24.1-r1-aarch64_cortex-a53.apk

include $(INCLUDE_DIR)/package.mk

define Package/luci-app-honk
  SECTION:=net
  CATEGORY:=Network
  TITLE:=Prebuilt luci-app-honk from kenzok8
  DEPENDS:=@TARGET_mediatek_filogic +cgi-io +curl +honk +jsonfilter +luci-base +rpcd +ucode-mod-socket
endef

define Build/Compile
endef

define Package/luci-app-honk/install
	$(STAGING_DIR_HOST)/bin/apk extract --allow-untrusted --destination $(1) "$(PREBUILT_KENZO_APK)"
endef

$(eval $(call BuildPackage,luci-app-honk))
