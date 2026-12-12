# FAQ

## Is ZeroTick safe?
Every change is recorded before it is applied, and nothing is applied until you press the apply button. You can review what each setting does through its tooltip. The Hybrid profile is designed to keep virtualization (WSL2, Docker) working.

## Can I undo everything?
Yes. Original Windows values are saved on first use and **Atomic Rollback** restores them. Rollback and the IFEO / QoS removal tools are available in every mode, free of charge. A Safe Mode compatible recovery script is also created, so you can restore settings even if Windows does not start normally.

## Does it work with anti-cheat (Vanguard, EAC, FACEIT)?
Profiles are built to be anti-cheat aware and avoid settings that those systems commonly flag. No optimizer can promise how a third-party anti-cheat will treat a system in the future, so check the game's own guidance if you are unsure, and use the Hybrid profile if you want the most conservative set.

## Which Windows versions are supported?
Windows 10 and Windows 11.

## What is ZeroMem?
A background service that purges the Windows standby list only when standby memory is high and free RAM is low. It does not touch the working sets of running games. It also keeps a 0.50 ms timer resolution active while the service runs.

## What is free and what needs a license?
The preview lets you review all 62 settings, run diagnostics, use the game benchmark, ZeroMem, basic maintenance (DNS, temp, shader cache) and all rollback tools. A license unlocks applying the full set of optimizations and the advanced features. See [zerotick.app](https://zerotick.app) for current pricing and refund terms.

## How do I uninstall it?
Open *Apps & features* in Windows, choose **ZeroTick Optimizer** and uninstall. Use Atomic Rollback first if you want your original settings restored.

## Where do I download it, and how do I check the file?
Only from [zerotick.app](https://zerotick.app). Compare the SHA-256 with the value in the [README](../README.md#verify-your-download).

## Is the source code available?
No. The application is closed source. This repository holds documentation, screenshots, release information and the public issue tracker.

## How do I get help?
Use [Discussions](https://github.com/zerotickapp/zerotick/discussions) for questions, [Issues](https://github.com/zerotickapp/zerotick/issues/new/choose) for bugs, or email support@zerotick.app.
