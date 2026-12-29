# Changelog

All notable changes to the public releases of ZeroTick Optimizer. The installer is only distributed from [zerotick.app](https://zerotick.app).

## 7.5.0 (2026-12-30)
- Seven basic settings can be applied without a license: background game recording, windowed game optimization (Windows 11), Game Mode, update sharing, sponsored apps, the Sticky Keys shortcut and the taskbar Widgets. ZeroTick can also create a restore point first.
- The free package names each setting it is about to change and asks you to confirm. Undo package changes puts back the settings it changed.
- If your selection has both free and licensed settings, ZeroTick applies the free ones and tells you how many need a license.
- Per-game settings have a new card in the Game tab: pick a game, see which of the four settings are on, and switch them one by one.
- With a license, the Simple view shows a button when a monitor runs below its top refresh rate. If you do not confirm the new rate within 15 seconds, the old one comes back. Guard Mode no longer raises the rate by itself.
- Turning the Sticky Keys shortcut off or back on takes effect at once, without signing out of Windows.
- The list for removing preinstalled apps shows each app's own icon.
- After updating, the Simple view packages can show as not applied, because they now also turn off the taskbar Widgets and the Sticky Keys shortcut. Press Apply once to add them.

## 7.4.2 (2026-12-28)
- Sponsored apps: the setting now also turns off suggested app installs and Start menu suggestions for your own account, so it no longer depends only on a policy that Windows Pro does not support.
- Classic right-click menu: on Windows 11 builds with the November 2026 update (KB5132061), ZeroTick adds the second registry entry the menu needs and removes it when you revert.
- Restore point: a new one is created even if Windows made one in the last 24 hours. The Windows limit is lifted only while ZeroTick creates its own point, then put back.
- Turning off PCIe and USB power saving now also covers USB 3 link power management, on PCs that have this setting.
- The RAM speed check compares the speed your modules report with the speed they run at. DDR3 and soldered laptop memory no longer get a wrong XMP warning.
- If you turned off staying in the tray, a first start that is cut short no longer turns it back on.
- ZeroTick no longer writes the GPU Priority value, because Windows does not use it. A backup of it from an earlier build can still be reverted.
- After updating, sponsored apps, the classic right-click menu and USB power saving can show as not applied if you had applied them before. Press Apply once to add the new part.

## 7.4.0 (2026-12-26)
- ZeroTick starts in the background when you sign in to Windows and keeps running in the system tray when you close the window. You can turn both off in Settings.
- For existing installs, this update turns both options on once, even if you had turned them off before, and shows a notification when it does.
- If you uninstall ZeroTick but keep your data, automatic start comes back on after a reinstall only if it was on.
- The installer was rebuilt on the same day under the same version number, with one small fix.

## 7.3.5 (2026-12-25)
- Setup runs only its own copy of the measurement tool, from a folder that only administrators can change. If some files cannot be deleted during uninstall, the uninstaller lists them.
- Backups of per-user settings record the Windows account they belong to. Another account on the same PC no longer changes or restores those settings, and ZeroTick tells you which account to use. For backups from earlier builds, this starts after you revert them once.
- If a Windows command takes too long, the backup is kept so you can still revert the setting. You are warned when the backup file cannot be read or saved.
- A setting is left unchanged if its current value could not be restored later. A single setting can be reverted even if your original power plan has been deleted.
- Guard Mode waits while a driver scan or installation is running.
- If you disable the ZeroTick startup task in Task Scheduler, it stays disabled.

## 7.3.4 (2026-12-25)
- The device ID used for licensing is calculated the same way on Turkish Windows as in every other language. Existing licenses keep working.
- Smart Game Mode no longer treats the Rockstar and Riot clients as games, so the power plan is not kept raised while only a client is open.
- Cancelling a Windows shutdown no longer closes ZeroTick in the tray, and if an update fails, the installed app opens again.
- Settings you revert in the Rollback Center now switch off too, so the next apply does not write them back. With instant apply on, switching a setting off reverts it even without a license.
- Guard Mode says when a setting could not be reapplied, and an unreadable backup file is reported as such instead of as nothing to revert.
- The leftover device list opens correctly when it finds a single device.

## 7.3.3 (2026-12-25)
- The ZeroMem memory chart keeps the last 24 hours on your PC, so it is still there after you close and reopen ZeroTick. A 24-hour range joins the 2 to 30 minute views.
- Cleaned, free and standby memory are shown in GB once they pass 1 GB.
- The chart no longer disappears in a smaller window; the page scrolls instead.

## 7.3.2 (2026-12-23)
- Power settings applied while a game is running now go to your own power plan. If Smart Game Mode has temporarily raised the plan, ZeroTick returns to yours first, compares the settings again and applies only what is missing, so the change stays after you close the game. If your plan cannot be restored, power settings are skipped and you are told why.
- An instant switch that could not be applied turns back off and shows the reason.
- The Simple view counts only the settings it actually applied.
- Several Chinese messages that were cut short now appear in full.
- The interactive preview on zerotick.app includes the Simple view, and its settings and hints match the desktop app.

## 7.3.1 (2026-12-20)
- OneDrive removal now verifies the official Microsoft signature and folder safety before running.
- Safe Mode recovery restores Windows services through the service manager so Windows Search and other services start cleanly.
- Drift checks now cover all five telemetry tasks, dynamic Razer services, and mouse and visual settings.
- Long gaming sessions clear closed background processes from EcoQoS and avoid repeating Standby memory purges when Alt-Tabbing between two monitored games.
- File Lock Unlocker clearly explains when a OneDrive or linked folder is skipped for safety, the UWP picker resizes cleanly on shorter windows, Guard Mode notifications follow your tray balloon preference, and online license checks use server time to protect against clock mismatches.

## 7.3.0 (2026-12-20)
- Keyboard profile selection: press Tab to move between profiles and Enter or Space to select one.
- Smoother color gradients shared across Simple and Advanced views, with long hardware names wrapping onto a second line.
- Simple view shows system check results separately from the selected package setting count, and the dashboard displays current free/standby memory separately from total memory cleared by ZeroMem.

## 7.2.0 (2026-12-19)
- Guard Mode: checks every 20 minutes (never during a game) for settings reverted by Windows Update or another app, reapplies them in the background, and notifies via the tray (settings requiring confirmation like VBS/Hypervisor are notified instead of changed automatically).
- Every (?) tooltip now starts with the plain-language FPS impact before technical details across all four languages.
- Simple view never touches battery, thermal or sleep settings on laptops, and laptop detection also recognizes gaming laptops reporting a desktop chassis.
- Before/After card only records a new reading after a real change, and the app shares the animated emerald theme with zerotick.app.

## 7.1.1 (2026-12-19)
- Safer restore: damaged backup records can no longer be interpreted as deletions, the last good backup copy is kept after recovery, and a setting counts as restored only when both registry type and value match.
- GameBench preserves history when the primary results file is missing and releases the in-game hotkey properly if startup fails.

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
