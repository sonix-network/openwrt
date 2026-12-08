# SPDX-License-Identifier: GPL-2.0-only

include ./common.mk

define Build/lgs352c-legacy-ramdisk
	$(STAGING_DIR_HOST)/bin/mkimage -A mips -O linux -T ramdisk -C none -a 0 -e 0 \
		-n "OpenWrt $(LINUX_VERSION) RAM root" \
		-d "$(KERNEL_BUILD_DIR)/initrd$(if $(TARGET_PER_DEVICE_ROOTFS),.$(ROOTFS_ID/$(DEVICE_NAME))).cpio$(strip $(call Build/initrd_compression))" "$@"
endef

define Device/linksys_lgs352c
  $(Device/uimage-rt-loader)
  SOC := rtl9311
  IMAGE_SIZE := 29696k
  KERNEL_SIZE := 10240k
  DEVICE_VENDOR := Linksys
  DEVICE_MODEL := LGS352C
  DEVICE_PACKAGES += kmod-hwmon-lm63
  BELKIN_MODEL := BKS-RTL93xx
  BELKIN_HEADER := 0x07600001
  LINKSYS_MODEL := 60422050
  PAGESIZE := 2048
  BLOCKSIZE := 128k
  UBINIZE_OPTS := -E 5
ifeq ($(IB),)
ifneq ($(CONFIG_TARGET_ROOTFS_INITRAMFS_SEPARATE),)
  ARTIFACTS := initramfs-ramdisk.bin
  ARTIFACT/initramfs-ramdisk.bin := lgs352c-legacy-ramdisk
endif
endif
  KERNEL := \
	$$(KERNEL) | \
	pad-to $$(BLOCKSIZE)
  IMAGE/sysupgrade.bin := \
	append-rootfs | \
	pad-rootfs | \
	sysupgrade-tar rootfs=$$$$@ | \
	append-metadata
endef
TARGET_DEVICES += linksys_lgs352c

define Build/append-lgs352c-recovery-dtb
	cat $(KDIR)/image-$(word 2,$(DEVICE_DTS)).dtb >> $@
endef

define Device/linksys_lgs352c-full-nand
  $(Device/linksys_lgs352c)
  DEVICE_VARIANT := Full NAND
  DEVICE_DTS := rtl9311_linksys_lgs352c-full-nand rtl9311_linksys_lgs352c-full-nand-recovery
  SUPPORTED_DEVICES := linksys,lgs352c-full-nand
  DEVICE_PACKAGES += nand-utils ustp tc-tiny kmod-sched-flower
  IMAGE_SIZE := 120832k
  UBINIZE_OPTS := -E 20
  KERNEL_INITRAMFS := kernel-bin | append-lgs352c-recovery-dtb | rt-compress | rt-loader | uImage none
endef
TARGET_DEVICES += linksys_lgs352c-full-nand
