include $(TOPDIR)/rules.mk

PKG_NAME:=luci-app-store
PKG_VERSION:=0.2.1
PKG_RELEASE:=1
PKG_BUILD_DEPENDS:=apk/host
PKGARCH:=all
PREBUILT_KENZO_APK:=$(TOPDIR)/reference/prebuilt-apk/luci-app-store-0.2.1-r1.apk

include $(INCLUDE_DIR)/package.mk

define Package/luci-app-store
  SECTION:=net
  CATEGORY:=Network
  TITLE:=Prebuilt luci-app-store
  DEPENDS:=@TARGET_mediatek_filogic +curl +libuci-lua +luci-lib-taskd +luci-lua-runtime +mount-utils +tar
endef

define Build/Compile
endef

define Package/luci-app-store/install
	$(STAGING_DIR_HOST)/bin/apk extract --allow-untrusted --destination $(1) "$(PREBUILT_KENZO_APK)"
endef

$(eval $(call BuildPackage,luci-app-store))
