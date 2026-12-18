# Changelog

All notable changes to the public releases of ZeroTick Optimizer. The installer is only distributed from [zerotick.app](https://zerotick.app).

## 7.1.0 (2026-12-19)
- New Simple view for people new to PC tuning: a health score, two packages (Balanced and Maximum), one "Speed up my PC" button, an automatic game boost switch and one-click maintenance on a single screen. New installs open in it; existing users keep the Advanced view, and the full interface is one click away.
- Balanced keeps the Windows power plan so the PC stays cool and quiet when idle. Maximum also turns on the Ultimate Performance plan and disables core parking on processors that benefit from it. Hovering a package lists every setting it changes.
- The Simple view never changes security protections (VBS, Hypervisor), removes apps or changes the display refresh rate. "Undo speed-up" reverts only what the Simple view applied, so settings made in the Advanced view stay as they are.
- Maintenance tiles: clean old temporary files, clear a corrupted shader cache, measure ping and tell whether the router or the provider is the problem, and repair Windows system files with DISM and SFC.
- The app checks for updates 2 minutes after it starts and every 6 hours, shows a banner when a new build is ready, and rejects an update manifest without a valid signature.

## 7.0.9 (2026-12-17)
- The app now keeps an eye on its own responsiveness. If the window ever freezes for more than two seconds, the duration and the last clicked control are written to the log, which makes freezes much easier to report.
- A Windows user-session lookup (WMI) now runs in the background so it can no longer stall the window.

## 7.0.8 (2026-12-17)
- Gentler first boot after applying optimizations. When ZeroTick starts in the tray at sign-in, the heavy background work (hardware scan, installed-game scan, old installer cleanup) waits about 90 seconds instead of competing with Windows while it is still warming up.
- Automatic standby purging is paused for the first three minutes after a tray start.
- The restart prompt now explains that Windows may reconfigure drivers and power settings during the first one or two boots.

## 7.0.7 (2026-12-17)
- Safer file handling for the ZeroMem counters.
- The 0.50 ms timer lock no longer writes to the registry when the backup state is not trusted, so a damaged backup is never overwritten.
- Smaller fixes to the online license check schedule and to refresh-rate detection.

## 7.0.6 (2026-12-17)
- ZeroMem counters (total freed, purge count) are now shared between the main window and the tray service, so the numbers stay consistent across sessions.

## 7.0.5 (2026-12-16)
- Mode cards rebalanced and reordered: Hybrid Core, Custom Matrix, Extreme. Extreme now covers the FPS & Kernel set except the MPO fix, MSI mode and linear mouse, and Hybrid is the conservative default.

## 7.0.4 (2026-12-16)
- Version bump alongside website updates. No functional changes in the app.

## 7.0.3 (2026-12-16)
- Fixes from a full code audit.

## 7.0.2 (2026-12-14)
- RSA-2048 signed silent auto-updater.
- 25 audit fixes across the app, installer and backend.

## 7.0.1 (2026-12-14)
- Direct update download from the app.
- Tools & Maintenance additions: File Lock Unlocker, Drift Check & Reinforce, custom DNS and a WinRT-based UWP removal path.
- Six more privacy settings.

## 7.0 (2026-12-12)
- First public release.
- Dark high-contrast interface with the ZeroMem memory history card.
