include $(TOPDIR)/rules.mk

PKG_NAME:=luci-lib-xterm
PKG_VERSION:=4.18.0
PKG_RELEASE:=
PKG_BUILD_DEPENDS:=apk/host
PKGARCH:=all
PREBUILT_KENZO_APK:=$(TOPDIR)/reference/prebuilt-apk/luci-lib-xterm-4.18.0.apk

include $(INCLUDE_DIR)/package.mk

define Package/luci-lib-xterm
  SECTION:=net
  CATEGORY:=Network
  TITLE:=Prebuilt luci-lib-xterm
  DEPENDS:=@TARGET_mediatek_filogic +luci-lua-runtime
endef

define Build/Compile
endef

define Package/luci-lib-xterm/install
	$(STAGING_DIR_HOST)/bin/apk extract --allow-untrusted --destination $(1) "$(PREBUILT_KENZO_APK)"
endef

$(eval $(call BuildPackage,luci-lib-xterm))
