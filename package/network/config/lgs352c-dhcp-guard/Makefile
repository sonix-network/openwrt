include $(TOPDIR)/rules.mk

PKG_NAME:=lgs352c-dhcp-guard
PKG_RELEASE:=1
PKG_LICENSE:=GPL-2.0-only

include $(INCLUDE_DIR)/package.mk

define Package/lgs352c-dhcp-guard
  SECTION:=net
  CATEGORY:=Network
  TITLE:=LGS352C hardware DHCPv4 guard helper
  DEPENDS:=@TARGET_realtek_rtl931x_nand +tc-tiny +kmod-sched-flower +uci +ip-bridge
endef

define Package/lgs352c-dhcp-guard/description
  Validate a single-VLAN bridge and its explicit trusted/untrusted port policy,
  then apply or verify hardware-only DHCPv4 server drops on untrusted ports.
  A single access port can be prepared before admission to the VLAN.
  No policy or service is enabled by installing this package.
endef

define Build/Compile
endef

define Package/lgs352c-dhcp-guard/install
	$(INSTALL_DIR) $(1)/usr/libexec/lgs352c
	$(INSTALL_BIN) ./files/apply-dhcp-guard $(1)/usr/libexec/lgs352c/
endef

$(eval $(call BuildPackage,lgs352c-dhcp-guard))
