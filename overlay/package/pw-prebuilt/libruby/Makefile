include $(TOPDIR)/rules.mk

PKG_NAME:=libruby
PKG_VERSION:=3.4.13
PKG_RELEASE:=1
PKG_BUILD_DEPENDS:=apk/host
PKGARCH:=aarch64_cortex-a53
PREBUILT_KENZO_APK:=$(TOPDIR)/reference/prebuilt-apk/libruby3.4-3.4.13-r1.apk

include $(INCLUDE_DIR)/package.mk

define Package/libruby
  SECTION:=net
  CATEGORY:=Network
  TITLE:=Prebuilt libruby
  ABI_VERSION:=3.4
  DEPENDS:=@TARGET_mediatek_filogic +libgmp +zlib
endef

define Build/Compile
endef

define Package/libruby/install
	$(STAGING_DIR_HOST)/bin/apk extract --allow-untrusted --destination $(1) "$(PREBUILT_KENZO_APK)"
endef

$(eval $(call BuildPackage,libruby))
