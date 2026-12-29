include $(TOPDIR)/rules.mk

PKG_NAME:=luci-app-openclash
PKG_VERSION:=0.48.002
PKG_RELEASE:=
PKG_BUILD_DEPENDS:=apk/host
PKGARCH:=all
PREBUILT_KENZO_APK:=$(TOPDIR)/reference/prebuilt-apk/luci-app-openclash-0.48.002.apk

include $(INCLUDE_DIR)/package.mk

define Package/luci-app-openclash
  SECTION:=net
  CATEGORY:=Network
  TITLE:=Prebuilt luci-app-openclash
  DEPENDS:=@TARGET_mediatek_filogic +bash +ca-bundle +curl +dnsmasq-full +ip-full +kmod-tun +luci-compat +ruby +ruby-yaml +unzip +kmod-inet-diag +kmod-nft-tproxy
endef

define Build/Compile
endef

define Package/luci-app-openclash/install
	$(STAGING_DIR_HOST)/bin/apk extract --allow-untrusted --destination $(1) "$(PREBUILT_KENZO_APK)"
endef

$(eval $(call BuildPackage,luci-app-openclash))
