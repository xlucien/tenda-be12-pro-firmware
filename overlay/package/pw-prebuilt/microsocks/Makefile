include $(TOPDIR)/rules.mk

PKG_NAME:=microsocks
PKG_VERSION:=1.0.5
PKG_RELEASE:=2
PKG_BUILD_DEPENDS:=apk/host
PKGARCH:=aarch64_cortex-a53
PREBUILT_KENZO_APK:=$(TOPDIR)/reference/prebuilt-apk/microsocks-1.0.5-r2.apk

include $(INCLUDE_DIR)/package.mk

define Package/microsocks
  SECTION:=net
  CATEGORY:=Network
  TITLE:=Prebuilt microsocks
  DEPENDS:=@TARGET_mediatek_filogic 
endef

define Build/Compile
endef

define Package/microsocks/install
	$(STAGING_DIR_HOST)/bin/apk extract --allow-untrusted --destination $(1) "$(PREBUILT_KENZO_APK)"
endef

$(eval $(call BuildPackage,microsocks))
