include $(TOPDIR)/rules.mk

PKG_NAME:=ruby-pstore
PKG_VERSION:=3.4.13
PKG_RELEASE:=1
PKG_BUILD_DEPENDS:=apk/host
PKGARCH:=aarch64_cortex-a53
PREBUILT_KENZO_APK:=$(TOPDIR)/reference/prebuilt-apk/ruby-pstore-3.4.13-r1.apk

include $(INCLUDE_DIR)/package.mk

define Package/ruby-pstore
  SECTION:=net
  CATEGORY:=Network
  TITLE:=Prebuilt ruby-pstore
  DEPENDS:=@TARGET_mediatek_filogic +ruby +ruby-digest +ruby-enc
endef

define Build/Compile
endef

define Package/ruby-pstore/install
	$(STAGING_DIR_HOST)/bin/apk extract --allow-untrusted --destination $(1) "$(PREBUILT_KENZO_APK)"
endef

$(eval $(call BuildPackage,ruby-pstore))
