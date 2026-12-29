include $(TOPDIR)/rules.mk

PKG_NAME:=ruby-digest
PKG_VERSION:=3.4.13
PKG_RELEASE:=1
PKG_BUILD_DEPENDS:=apk/host
PKGARCH:=aarch64_cortex-a53
PREBUILT_KENZO_APK:=$(TOPDIR)/reference/prebuilt-apk/ruby-digest-3.4.13-r1.apk

include $(INCLUDE_DIR)/package.mk

define Package/ruby-digest
  SECTION:=net
  CATEGORY:=Network
  TITLE:=Prebuilt ruby-digest
  DEPENDS:=@TARGET_mediatek_filogic +ruby
endef

define Build/Compile
endef

define Package/ruby-digest/install
	$(STAGING_DIR_HOST)/bin/apk extract --allow-untrusted --destination $(1) "$(PREBUILT_KENZO_APK)"
endef

$(eval $(call BuildPackage,ruby-digest))
