include $(TOPDIR)/rules.mk

PKG_NAME:=tcping
PKG_VERSION:=2020.07.04~db910183
PKG_RELEASE:=1
PKG_BUILD_DEPENDS:=apk/host
PKGARCH:=aarch64_cortex-a53
PREBUILT_KENZO_APK:=$(TOPDIR)/reference/prebuilt-apk/tcping-2020.07.04~db910183-r1.apk

include $(INCLUDE_DIR)/package.mk

define Package/tcping
  SECTION:=net
  CATEGORY:=Network
  TITLE:=Prebuilt tcping
  DEPENDS:=@TARGET_mediatek_filogic 
endef

define Build/Compile
endef

define Package/tcping/install
	$(STAGING_DIR_HOST)/bin/apk extract --allow-untrusted --destination $(1) "$(PREBUILT_KENZO_APK)"
endef

$(eval $(call BuildPackage,tcping))
