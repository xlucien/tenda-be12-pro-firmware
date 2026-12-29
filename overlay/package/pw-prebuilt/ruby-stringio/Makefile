include $(TOPDIR)/rules.mk

PKG_NAME:=ruby-stringio
PKG_VERSION:=3.4.13
PKG_RELEASE:=1
PKG_BUILD_DEPENDS:=apk/host
PKGARCH:=aarch64_cortex-a53
PREBUILT_KENZO_APK:=$(TOPDIR)/reference/prebuilt-apk/ruby-stringio-3.4.13-r1.apk

include $(INCLUDE_DIR)/package.mk

define Package/ruby-stringio
  SECTION:=net
  CATEGORY:=Network
  TITLE:=Prebuilt ruby-stringio
  DEPENDS:=@TARGET_mediatek_filogic +ruby
endef

define Build/Compile
endef

define Package/ruby-stringio/install
	$(STAGING_DIR_HOST)/bin/apk extract --allow-untrusted --destination $(1) "$(PREBUILT_KENZO_APK)"
endef

$(eval $(call BuildPackage,ruby-stringio))
