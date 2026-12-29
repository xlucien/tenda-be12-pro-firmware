include $(TOPDIR)/rules.mk

PKG_NAME:=openclash-meta-core
PKG_VERSION:=20261228
PKG_RELEASE:=1
PKG_LICENSE:=GPL-3.0-only

include $(INCLUDE_DIR)/package.mk

define Package/openclash-meta-core
  SECTION:=net
  CATEGORY:=Network
  TITLE:=OpenClash Meta ARM64 core
  DEPENDS:=@TARGET_mediatek_filogic +luci-app-openclash
endef

define Build/Compile
endef

define Package/openclash-meta-core/install
	$(INSTALL_DIR) $(1)/etc/openclash/core
	tar -xOzf $(TOPDIR)/reference/openclash-meta-arm64.tar.gz clash > $(1)/etc/openclash/core/clash_meta
	chmod 0755 $(1)/etc/openclash/core/clash_meta
endef

$(eval $(call BuildPackage,openclash-meta-core))
