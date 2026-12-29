include $(TOPDIR)/rules.mk

PKG_NAME:=luci-lib-taskd
PKG_VERSION:=1.0.26
PKG_RELEASE:=
PKG_BUILD_DEPENDS:=apk/host
PKGARCH:=all
PREBUILT_KENZO_APK:=$(TOPDIR)/reference/prebuilt-apk/luci-lib-taskd-1.0.26.apk

include $(INCLUDE_DIR)/package.mk

define Package/luci-lib-taskd
  SECTION:=net
  CATEGORY:=Network
  TITLE:=Prebuilt luci-lib-taskd
  DEPENDS:=@TARGET_mediatek_filogic +luci-lib-xterm +luci-lua-runtime +taskd
endef

define Build/Compile
endef

define Package/luci-lib-taskd/install
	$(STAGING_DIR_HOST)/bin/apk extract --allow-untrusted --destination $(1) "$(PREBUILT_KENZO_APK)"
endef

$(eval $(call BuildPackage,luci-lib-taskd))
