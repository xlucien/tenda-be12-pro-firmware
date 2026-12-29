include $(TOPDIR)/rules.mk

PKG_NAME:=libyaml
PKG_VERSION:=0.2.5
PKG_RELEASE:=2
PKG_BUILD_DEPENDS:=apk/host
PKGARCH:=aarch64_cortex-a53
PREBUILT_KENZO_APK:=$(TOPDIR)/reference/prebuilt-apk/libyaml-0.2.5-r2.apk

include $(INCLUDE_DIR)/package.mk

define Package/libyaml
  SECTION:=net
  CATEGORY:=Network
  TITLE:=Prebuilt libyaml
  DEPENDS:=@TARGET_mediatek_filogic 
endef

define Build/Compile
endef

define Package/libyaml/install
	$(STAGING_DIR_HOST)/bin/apk extract --allow-untrusted --destination $(1) "$(PREBUILT_KENZO_APK)"
endef

$(eval $(call BuildPackage,libyaml))
