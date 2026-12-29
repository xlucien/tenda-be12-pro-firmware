include $(TOPDIR)/rules.mk

PKG_NAME:=lyaml
PKG_VERSION:=6.2.7
PKG_RELEASE:=2
PKG_BUILD_DEPENDS:=apk/host
PKGARCH:=aarch64_cortex-a53
PREBUILT_KENZO_APK:=$(TOPDIR)/reference/prebuilt-apk/lyaml-6.2.7-r2.apk

include $(INCLUDE_DIR)/package.mk

define Package/lyaml
  SECTION:=net
  CATEGORY:=Network
  TITLE:=Prebuilt lyaml
  DEPENDS:=@TARGET_mediatek_filogic +libyaml +lua
endef

define Build/Compile
endef

define Package/lyaml/install
	$(STAGING_DIR_HOST)/bin/apk extract --allow-untrusted --destination $(1) "$(PREBUILT_KENZO_APK)"
endef

$(eval $(call BuildPackage,lyaml))
