include $(TOPDIR)/rules.mk

PKG_NAME:=lgs352c-option82
PKG_RELEASE:=1
PKG_LICENSE:=GPL-2.0-only

include $(INCLUDE_DIR)/package.mk

define Package/lgs352c-option82
  SECTION:=net
  CATEGORY:=Network
  TITLE:=LGS352C DHCPv4 Option 82 forwarding helper
  DEPENDS:=@TARGET_realtek_rtl931x_nand +python3 +ip-bridge
endef

define Package/lgs352c-option82/description
  Forward DHCPv4 intercepted by the LGS352C switch on one untagged VLAN.
  An administrator supplies the access port policy and enables the service.
endef

define Package/lgs352c-option82/conffiles
/etc/config/lgs352c-option82
endef

define Build/Compile
endef

define Package/lgs352c-option82/install
	$(INSTALL_DIR) $(1)/usr/libexec/lgs352c $(1)/etc/init.d $(1)/etc/config
	$(INSTALL_BIN) ./files/option82 $(1)/usr/libexec/lgs352c/
	$(INSTALL_BIN) ./files/lgs352c-option82.init $(1)/etc/init.d/lgs352c-option82
	$(INSTALL_CONF) ./files/lgs352c-option82.config $(1)/etc/config/lgs352c-option82
endef

$(eval $(call BuildPackage,lgs352c-option82))
