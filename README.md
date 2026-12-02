# LimitMark — Claude Code & Codex usage limit tracker for Windows

**LimitMark** keeps your AI coding limits in view on Windows 11: Claude Code and Claude plan limits
(5-hour session, weekly and per-model weekly), OpenAI Codex usage windows, Cursor usage, GitHub Copilot
premium requests and OpenRouter API key quota, balance and spend — in one window, a live tray icon,
an always-on-top Mini view and a Windows 11 widget.

<p align="center"><a href="https://apps.microsoft.com/detail/9NVV81X04799?cid=lm_github_readme"><img src="https://get.microsoft.com/images/en-us%20dark.svg" width="200" alt="Get it from Microsoft Store"></a></p>

<!-- offer:start -->
> **Launch offer:** free on the Microsoft Store until January 31, 2027 (regular price $9.99).
<!-- offer:end -->

![LimitMark showing Codex, Claude 5-hour and weekly limits and OpenRouter spend](img/hero.webp)

## Why

Claude and Codex plans meter usage in rolling windows. Checking what is left means opening
claude.ai settings, typing `/usage` or `/status`, one account at a time. LimitMark polls them for you.

- **Every limit and reset** — Claude 5-hour / weekly / per-model weekly, Codex windows, Copilot premium requests, Cursor usage, OpenRouter key quota and spend.
- **Several accounts side by side** — work and personal Claude Code profiles, the Claude desktop app, Codex.
- **History, pace and forecast** — charts from 24 hours to 90 days, pace in the current window, optional exhaustion forecast.
- **Notifications** — low remaining, recovery, and resets about to expire.
- **Local analytics** — Codex and Claude usage by model, project and session.
- **Private** — reuses official CLI / app sign-ins read-only, DPAPI-encrypted keys, no telemetry. Reading quotas never runs a model.

Requires Windows 11 22H2 or later (x64).

## Guides

- [Claude usage limits explained: the 5-hour session and weekly caps](https://fomind98.github.io/limitmark/claude-usage-limits.html)
- [How to check Claude Code usage on Windows](https://fomind98.github.io/limitmark/check-claude-code-usage-windows.html)
- [Codex usage limits: how they work and how to check what is left](https://fomind98.github.io/limitmark/codex-usage-limits.html)
- [CodexBar for Windows: the alternatives that work in 2026](https://fomind98.github.io/limitmark/codexbar-for-windows.html)
- [Best Claude usage trackers for Windows (2026 comparison)](https://fomind98.github.io/limitmark/best-claude-usage-trackers-windows.html)

## Feedback

Bug reports and feature requests: [open an issue](https://github.com/FominD98/limitmark/issues).

---

This repository hosts the [LimitMark website](https://fomind98.github.io/limitmark/) (built with `python _build/build.py`).
LimitMark is an independent app and is not affiliated with Anthropic, OpenAI, Anysphere (Cursor), GitHub or OpenRouter.
[Privacy policy](https://fomind98.github.io/limitmark/privacy.html).
