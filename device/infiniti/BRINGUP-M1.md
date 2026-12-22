# OnePlus 15 (infiniti), CPH2749 USB probe

2026-12-21. Offline experiment only. No device access, consent for device work,
unlocked bootloader, recovery path or running Linux assumed. No install image.
This descriptor deliberately has no writable partitions or boot images.

## Reproduce on a Linux host

Use an empty workspace outside the kernel checkout. Install git, cpp, dtc
(including fdtget and fdtoverlay), make, gcc, flex, bison and standard kernel
build dependencies. Run from this Omamobile checkout.

```sh
src=$HOME/src/infiniti-linux
git clone --no-checkout https://github.com/Xlie-Electronic-Customs/linux.git "$src"
git -C "$src" checkout --detach 3502af364a419e9a529d1828f4fce54741fe805a
tests/infiniti-probe "$src"
tools/build-infiniti-probe "$src" "$HOME/infiniti-config" --config-only
```

Low risk, host files only. Expect a DTB and resolved arm64 .config.
The Linux dummy tools check dependencies without compiling arm64 code.
Stop on any failed check. Keep the output for diagnosis or discard only that
new output directory. Each run needs a fresh directory. Omit --config-only
for just the DTB. Do not use the generic kernel target for the probe.

Optional host build with LLVM, LLVM binutils, bc, libelf, OpenSSL, and an
executable static AArch64 BusyBox including sh, mount, mkdir, ln and sleep:

```sh
tools/build-infiniti-probe "$src" "$HOME/infiniti-image" /path/to/arm64/busybox
```

Expect arch/arm64/boot/Image.gz with a built-in initramfs and a separate
infiniti-m1.dtb. Stop if the applets or ABI are unverified, compilation fails
or the initramfs lacks /init. Rollback is the same as above. Neither file
alone is an Android boot image. No phone commands belong in this procedure.

## Why a separate build

The [pinned Qualcomm tree](https://github.com/Xlie-Electronic-Customs/linux/tree/3502af364a419e9a529d1828f4fce54741fe805a/arch/arm64/boot/dts/qcom)
lists both global and China overlays on its combined infiniti target. Build
common plus global only. Check project 24863 on the plugin before merging,
then the root compatible and AA601 panel on the merged tree. Overlay root
metadata does not automatically become a property of the merged root. The
common tree already declares AA601, so a panel check alone is insufficient.
This DTB requires a future loader that passes it explicitly. Do not assume
ABL will select it, fix up memory or preserve the disabled nodes.

The probe requests peripheral mode at USB 2 speed. Both PHYs are still
referenced. QMP_COMBO stayed modular until its QMP parent was built in.
No storage driver, remoteproc or external initramfs. Display, touch, audio
amps, haptics, flash LED, NFC, Wi-Fi, Bluetooth, IPA and GPU paths are
disabled in the probe tree. Vendor memory reservations and PMIC defaults
still need scrutiny. A RAM target alone cannot establish safe hardware use.

## Gates before a first hardware experiment

1. Verify owner approval, SKU, project, installed firmware, supported unlock
   path and exact stock recovery materials. Stop without independent recovery.
2. Inspect matching stock headers, memory ranges, reserved regions, overlay
   selection, power limits and ABL handoff. Prove how to supply the kernel
   and DTB without persistence. The OnePlus 13 chainloader is board-specific.
   Do not copy its addresses, slot flags, splash fixups or GPT procedure.
3. Review a separate attended runbook including forced recovery, thermal
   limits, a bounded observation window and host logging. No such runbook
   exists yet. A blank display is expected. The future success criterion is
   the USB product "infiniti M1 RAM probe" and repeated ACM text
   "Omamobile infiniti M1 reached init". No shell or network is exported.
   Silence cannot distinguish loader failure from a PHY or init failure.
4. Add a RAM root with authenticated USB access before display and touch.
   Only consider persistence after mapping every UFS LUN, testing read-only
   policy, confirming slot accounting, backups and a proven stock return.
   Keep the installer disabled throughout M1.

## Verification record

2026-12-21, no running kernel release. Host test checked command refusals,
compiled the board and regional overlay, merged and inspected the DTB and
resolved the Kconfig fragment. The source has duplicate unit-address warnings
for shared controller addresses and the shared config reassigns two symbols.
No schema validation, LLVM Image build, bootloader test or hardware result.
