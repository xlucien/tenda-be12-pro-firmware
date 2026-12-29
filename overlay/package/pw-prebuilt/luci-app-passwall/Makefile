include $(TOPDIR)/rules.mk

PKG_NAME:=luci-app-passwall
PKG_VERSION:=26.12.13
PKG_RELEASE:=1
PKG_BUILD_DEPENDS:=apk/host
PKGARCH:=all
PREBUILT_KENZO_APK:=$(TOPDIR)/reference/prebuilt-apk/25.12+_luci-app-passwall-26.12.13-r1.apk

include $(INCLUDE_DIR)/package.mk

define Package/luci-app-passwall
  SECTION:=net
  CATEGORY:=Network
  TITLE:=Prebuilt luci-app-passwall
  DEPENDS:=@TARGET_mediatek_filogic +chinadns-ng +coreutils +coreutils-base64 +coreutils-nohup +coreutils-timeout +curl +dns2socks +dnsmasq-full +ip-full +libuci-lua +lua +luci-compat +luci-lib-jsonc +luci-lua-runtime +lyaml +microsocks +resolveip +tcping
endef

define Build/Compile
endef

define Package/luci-app-passwall/install
	$(STAGING_DIR_HOST)/bin/apk extract --allow-untrusted --destination $(1) "$(PREBUILT_KENZO_APK)"
endef

$(eval $(call BuildPackage,luci-app-passwall))
