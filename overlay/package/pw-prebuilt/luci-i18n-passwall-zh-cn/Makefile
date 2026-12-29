include $(TOPDIR)/rules.mk

PKG_NAME:=luci-i18n-passwall-zh-cn
PKG_VERSION:=26.12.13
PKG_RELEASE:=
PKG_BUILD_DEPENDS:=apk/host
PKGARCH:=all
PREBUILT_KENZO_APK:=$(TOPDIR)/reference/prebuilt-apk/25.12+_luci-i18n-passwall-zh-cn-26.12.13.apk

include $(INCLUDE_DIR)/package.mk

define Package/luci-i18n-passwall-zh-cn
  SECTION:=net
  CATEGORY:=Network
  TITLE:=Prebuilt luci-i18n-passwall-zh-cn
  DEPENDS:=@TARGET_mediatek_filogic +luci-app-passwall
endef

define Build/Compile
endef

define Package/luci-i18n-passwall-zh-cn/install
	$(STAGING_DIR_HOST)/bin/apk extract --allow-untrusted --destination $(1) "$(PREBUILT_KENZO_APK)"
endef

$(eval $(call BuildPackage,luci-i18n-passwall-zh-cn))
