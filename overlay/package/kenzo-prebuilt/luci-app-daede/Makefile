include $(TOPDIR)/rules.mk

PKG_NAME:=luci-app-daede
PKG_VERSION:=1.17.1
PKG_RELEASE:=1
PKG_BUILD_DEPENDS:=apk/host
PKGARCH:=all
PREBUILT_KENZO_APK:=$(TOPDIR)/reference/prebuilt-apk/luci-app-daede-1.17.1-r1-aarch64_cortex-a53.apk

include $(INCLUDE_DIR)/package.mk

define Package/luci-app-daede
  SECTION:=net
  CATEGORY:=Network
  TITLE:=Prebuilt luci-app-daede from kenzok8
  DEPENDS:=@TARGET_mediatek_filogic +curl +daed +luci-base +ucode-mod-socket
endef

define Build/Compile
endef

define Package/luci-app-daede/install
	$(STAGING_DIR_HOST)/bin/apk extract --allow-untrusted --destination $(1) "$(PREBUILT_KENZO_APK)"
endef

$(eval $(call BuildPackage,luci-app-daede))
