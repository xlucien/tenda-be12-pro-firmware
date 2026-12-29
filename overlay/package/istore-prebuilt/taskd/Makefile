include $(TOPDIR)/rules.mk

PKG_NAME:=taskd
PKG_VERSION:=1.0.3
PKG_RELEASE:=2
PKG_BUILD_DEPENDS:=apk/host
PKGARCH:=all
PREBUILT_KENZO_APK:=$(TOPDIR)/reference/prebuilt-apk/taskd-1.0.3-r2.apk

include $(INCLUDE_DIR)/package.mk

define Package/taskd
  SECTION:=net
  CATEGORY:=Network
  TITLE:=Prebuilt taskd
  DEPENDS:=@TARGET_mediatek_filogic +coreutils +coreutils-stty +procd +script-utils
endef

define Build/Compile
endef

define Package/taskd/install
	$(STAGING_DIR_HOST)/bin/apk extract --allow-untrusted --destination $(1) "$(PREBUILT_KENZO_APK)"
endef

$(eval $(call BuildPackage,taskd))
