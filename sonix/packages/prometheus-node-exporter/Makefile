# SPDX-License-Identifier: GPL-2.0-only

include $(TOPDIR)/rules.mk

PKG_NAME:=prometheus-node-exporter
PKG_VERSION:=1.8.2
PKG_RELEASE:=2
PKG_SOURCE:=node_exporter-$(PKG_VERSION).tar.gz
PKG_SOURCE_URL:=https://codeload.github.com/prometheus/node_exporter/tar.gz/refs/tags/v$(PKG_VERSION)?
PKG_HASH:=f615c70be816550498dd6a505391dbed1a896705eff842628de13a1fa7654e8f
PKG_BUILD_DIR:=$(BUILD_DIR)/node_exporter-$(PKG_VERSION)
PKG_LICENSE:=Apache-2.0
PKG_LICENSE_FILES:=LICENSE

PKG_BUILD_DEPENDS:=golang/host
PKG_BUILD_PARALLEL:=1
PKG_BUILD_FLAGS:=no-mips16

GO_PKG:=github.com/prometheus/node_exporter
GO_PKG_BUILD_PKG:=$(GO_PKG)
GO_PKG_GCFLAGS:=all=-l
GO_PKG_TAGS:=nosystemd,nologind,nosupervisord,norunit
GO_PKG_LDFLAGS_X:=github.com/prometheus/common/version.Version=$(PKG_VERSION)

include $(INCLUDE_DIR)/package.mk
include $(TOPDIR)/feeds/packages/lang/golang/golang-package.mk

# Use the target's soft-float settings and omit the cgo bridge.
GO_PKG_TARGET_VARS += CGO_ENABLED=0
GO_PKG_ENABLE_PIE:=
GO_PKG_DEFAULT_LDFLAGS:=-linkmode internal -s -w -buildid=

define Package/prometheus-node-exporter
  SECTION:=utils
  CATEGORY:=Utilities
  TITLE:=Prometheus node exporter
  URL:=https://github.com/prometheus/node_exporter
  DEPENDS:=@TARGET_realtek_rtl931x_nand $(GO_ARCH_DEPENDS)
endef

define Package/prometheus-node-exporter/description
  Export hardware and operating system metrics in Prometheus format.
endef

define Package/prometheus-node-exporter/install
	$(call GoPackage/Package/Install/Bin,$(1))
	$(INSTALL_DIR) $(1)/etc/init.d
	$(INSTALL_BIN) ./files/prometheus-node-exporter.init $(1)/etc/init.d/prometheus-node-exporter
endef

$(eval $(call BuildPackage,prometheus-node-exporter))
