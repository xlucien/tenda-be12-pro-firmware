include $(TOPDIR)/rules.mk

PKG_NAME:=dns2socks
PKG_VERSION:=2.1
PKG_RELEASE:=2
PKG_BUILD_DEPENDS:=apk/host
PKGARCH:=aarch64_cortex-a53
PREBUILT_KENZO_APK:=$(TOPDIR)/reference/prebuilt-apk/dns2socks-2.1-r2.apk

include $(INCLUDE_DIR)/package.mk

define Package/dns2socks
  SECTION:=net
  CATEGORY:=Network
  TITLE:=Prebuilt dns2socks
  DEPENDS:=@TARGET_mediatek_filogic 
endef

define Build/Compile
endef

define Package/dns2socks/install
	$(STAGING_DIR_HOST)/bin/apk extract --allow-untrusted --destination $(1) "$(PREBUILT_KENZO_APK)"
endef

$(eval $(call BuildPackage,dns2socks))
