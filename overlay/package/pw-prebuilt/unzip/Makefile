include $(TOPDIR)/rules.mk

PKG_NAME:=unzip
PKG_VERSION:=6.0
PKG_RELEASE:=9
PKG_BUILD_DEPENDS:=apk/host
PKGARCH:=aarch64_cortex-a53
PREBUILT_KENZO_APK:=$(TOPDIR)/reference/prebuilt-apk/unzip-6.0-r9.apk

include $(INCLUDE_DIR)/package.mk

define Package/unzip
  SECTION:=net
  CATEGORY:=Network
  TITLE:=Prebuilt unzip
  DEPENDS:=@TARGET_mediatek_filogic 
endef

define Build/Compile
endef

define Package/unzip/install
	$(STAGING_DIR_HOST)/bin/apk extract --allow-untrusted --destination $(1) "$(PREBUILT_KENZO_APK)"
endef

$(eval $(call BuildPackage,unzip))
