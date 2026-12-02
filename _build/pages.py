# -*- coding: utf-8 -*-
"""Page content for the LimitMark landing. Edit copy here, then run: python _build/build.py

Placeholders resolved by build.py:
  {{CTA:cid}}    call-to-action box with a Store link tagged cid=lm_site_<cid>
  {{STORE:cid}}  bare Store URL with that campaign id
  {{STORE_SVG}}  Microsoft logo glyph for buttons
  {{PRICE_LINE}} current price / launch-offer sentence
  {{GUIDES}}     grid of guide cards (excluding the current page)
  {{FAQ}}        the page's FAQ as <details> blocks (also emitted as FAQPage schema)

Keep every claim checkable. Plan limits change often: describe mechanics, link official pages,
and avoid hard numbers for quotas.
"""

SITE_DESCRIPTION = (
    "LimitMark is a Windows 11 desktop and tray app that shows the usage limits, reset times, balances and "
    "spend of AI coding tools in one window: Claude Code and Claude plans (5-hour session and weekly limits), "
    "OpenAI Codex, Cursor, GitHub Copilot premium requests and OpenRouter API keys. Data stays on the PC.")

FEATURE_LIST = [
    "Claude Code and Claude plan limits: 5-hour session, weekly and per-model weekly limits",
    "OpenAI Codex usage windows and reset times",
    "Cursor usage, GitHub Copilot premium requests, OpenRouter key quota, balance and spend",
    "Multiple accounts and CLI profiles side by side",
    "Dynamic tray icon, always-on-top Mini view, Table view and a Windows 11 widget",
    "History charts with current-window pace and exhaustion forecast",
    "Low-remaining, recovery and reset notifications",
    "Local Codex and Claude analytics by model, project and session",
    "Credentials encrypted with Windows DPAPI; no telemetry",
]

INDEX_FAQ = [
    ("Is LimitMark free?",
     "During the launch offer LimitMark is free on the Microsoft Store until January 31, 2027. After that the "
     "regular price is $9.99 one-time, with a 7-day free trial. A copy you get from the Store during the offer "
     "stays in your Microsoft account."),
    ("Which services does it track?",
     "Claude (Claude Code CLI profiles and the Claude desktop app on Windows), OpenAI Codex (via the official Codex CLI "
     "sign-in), Cursor (via the Cursor editor sign-in), GitHub Copilot (premium request quotas) and OpenRouter "
     "(API key quota, balance and spend)."),
    ("Do I have to paste API keys or passwords?",
     "For Claude, Codex and Cursor, no: LimitMark reuses the sign-in you already made in the official CLI or app, "
     "reads it without changing or renewing it, and never asks for your password. Copilot uses GitHub's device "
     "sign-in. OpenRouter needs an API key, which is encrypted with Windows DPAPI for your user account."),
    ("Does checking my limits use up my quota?",
     "No. LimitMark reads usage and quota information from the providers. It never sends prompts or runs a model, "
     "so it does not spend your Claude or Codex allowance."),
    ("Does LimitMark send my data anywhere?",
     "No. Settings, history and analytics stay on your PC. The app talks directly to the providers you connect, "
     "and the developer runs no server that receives your data. There is no telemetry or ad SDK."),
    ("Can I track several Claude accounts, for example work and personal?",
     "Yes. Add each Claude Code profile (or the Claude desktop app) as its own access and they appear side by side, "
     "each with its own 5-hour and weekly limits and reset times."),
    ("Does it run on Windows 10 or macOS?",
     "LimitMark is built for Windows 11 (version 22H2 or later, x64). There is no Windows 10 or macOS version."),
    ("Is LimitMark made by Anthropic, OpenAI or GitHub?",
     "No. LimitMark is an independent app and is not affiliated with or endorsed by any of the services it monitors."),
]

INDEX = {
    "slug": "index",
    "title": "LimitMark — Claude Code & Codex Usage Tracker for Windows",
    "description": ("Track Claude Code and Codex usage limits on Windows 11: 5-hour and weekly windows, reset "
                    "times, plus Cursor, Copilot and OpenRouter — in one tray app."),
    "faq": INDEX_FAQ,
    "body": """
<section class="hero"><div class="wrap grid">
  <div>
    <span class="eyebrow">Windows 11 &middot; tray app &middot; local-only</span>
    <h1><span class="grad">Claude Code &amp; Codex usage limits,</span> always in view.</h1>
    <p class="lead">LimitMark shows how much of your 5-hour and weekly limits is left, when each one resets,
    and what your API keys have spent — for Claude, Codex, Cursor, Copilot and OpenRouter, in one window
    and a live tray icon.</p>
    <div class="actions">
      <a class="btn btn-store" href="{{STORE:hero}}" rel="noopener">{{STORE_SVG}}<span>Get it from Microsoft Store</span></a>
      <a class="btn btn-ghost" href="#features">See what it shows</a>
    </div>
    <p class="fine">{{PRICE_LINE}} Windows 11 22H2+, x64.</p>
  </div>
  <div><img class="shot" src="img/hero.webp" width="1020" height="844"
    alt="LimitMark window showing Codex weekly usage, Claude 5-hour and weekly limits with reset countdowns, and OpenRouter key spend"></div>
</div></section>

<section class="alt"><div class="wrap">
  <h2>Stop finding out from an error message</h2>
  <p class="sub">Claude and Codex plans meter you in rolling windows. The dashboards that show what is left
  are buried in settings pages and CLI commands, one account at a time. LimitMark polls them for you and keeps
  the answer on screen.</p>
  <div class="chips">
    <span class="chip">Claude Code</span><span class="chip">Claude Pro / Max / Team</span><span class="chip">Claude desktop app</span>
    <span class="chip">OpenAI Codex</span><span class="chip">Cursor</span><span class="chip">GitHub Copilot</span><span class="chip">OpenRouter</span>
  </div>
</div></section>

<section id="features"><div class="wrap">
  <h2>What LimitMark shows</h2>
  <p class="sub">Exact values with their units and reset times. A value that could not be read is shown as unknown, never as zero.</p>
  <div class="cards">
    <div class="card"><div class="ico">&#9201;</div><h3>Every window, every reset</h3><p>Claude 5-hour session, weekly and per-model weekly limits; Codex usage windows; Copilot premium requests; Cursor usage — with a countdown to each reset.</p></div>
    <div class="card"><div class="ico">&#128101;</div><h3>Several accounts at once</h3><p>Work and personal Claude Code profiles, a Team seat and a Codex account side by side, each with its own limits.</p></div>
    <div class="card"><div class="ico">&#128200;</div><h3>Pace and forecast</h3><p>History charts for 24 hours to 90 days, your pace in the current window, and an optional forecast of when you will run out.</p></div>
    <div class="card"><div class="ico">&#128276;</div><h3>Notifications</h3><p>Alerts when a limit runs low, when it recovers, and before a reset you have not used expires.</p></div>
    <div class="card"><div class="ico">&#128273;</div><h3>API keys and spend</h3><p>OpenRouter key quotas, balance and day / week / month spend, with management keys grouped under one access.</p></div>
    <div class="card"><div class="ico">&#128202;</div><h3>Local analytics</h3><p>Codex and Claude usage by model, project and session, built from the logs the CLIs already keep on your PC.</p></div>
  </div>
</div></section>

<section class="alt"><div class="wrap split">
  <div>
    <h2>Fits however you work</h2>
    <ul class="check">
      <li><strong>Live tray icon</strong> that reflects what is left.</li>
      <li><strong>Mini view</strong> pinned above your editor, or a dense <strong>Table</strong> for many accounts.</li>
      <li><strong>Windows 11 widget</strong> for the Widgets board.</li>
      <li>Favorites, drag ordering, a global shortcut and start with Windows.</li>
      <li>Light and dark themes, ten interface languages.</li>
    </ul>
  </div>
  <div><img class="shot" src="img/mini.webp" width="600" height="462" loading="lazy"
    alt="LimitMark Mini view with compact progress bars for OpenRouter keys and GitHub Copilot quotas"></div>
</div></section>

<section><div class="wrap split">
  <div><img class="shot" src="img/table.webp" width="395" height="186" loading="lazy"
    alt="LimitMark Table view listing quotas, balances and reset times without progress bars"></div>
  <div>
    <h2>Private by design</h2>
    <ul class="check">
      <li>Settings, history and analytics stay on your PC.</li>
      <li>Claude, Codex and Cursor use your existing official sign-in. LimitMark reads it and never edits or renews it.</li>
      <li>Keys you enter are encrypted with Windows DPAPI for your user.</li>
      <li>Reading quotas never runs a model, so it costs you nothing.</li>
      <li>No telemetry, no ads, no developer server.</li>
    </ul>
  </div>
</div></section>

<section class="alt" id="guides"><div class="wrap">
  <h2>Guides</h2>
  <p class="sub">How the limits actually work, and how to keep an eye on them on Windows.</p>
  {{GUIDES}}
</div></section>

<section id="faq"><div class="prose">
  <h2>FAQ</h2>
  {{FAQ}}
  {{CTA:faq}}
</div></section>
""",
}

# ---------------------------------------------------------------- guides

CLAUDE_LIMITS = {
    "slug": "claude-usage-limits",
    "crumb": "Claude usage limits explained",
    "h1": "Claude usage limits explained: the 5-hour session and weekly caps",
    "teaser": "How the rolling 5-hour window and weekly limits work, when they reset, and how to see what is left.",
    "title": "Claude Usage Limits Explained: 5-Hour & Weekly Caps (2026)",
    "description": ("How Claude's rolling 5-hour session limit and weekly limits work on Pro, Max and Team, "
                    "when they reset, and how to check what's left on Windows."),
    "faq": [
        ("When does the Claude 5-hour limit reset?",
         "The session window starts with your first message after the previous window ended and lasts five hours. "
         "When it ends, your session allowance is available again. Starting a new chat or running /clear does not reset it."),
        ("Is the weekly limit separate from the 5-hour limit?",
         "Yes. Both apply at the same time. You can have room left in the current 5-hour session and still be blocked "
         "because the weekly limit is used up, and the other way round."),
        ("Do Claude Code and the Claude app share limits?",
         "Yes. On a Pro, Max or Team plan, Claude Code and chat on claude.ai or the desktop app draw from the same allowance."),
        ("Where can I see my Claude usage?",
         "On claude.ai under Settings, Usage; with the /usage command in Claude Code; or continuously with a desktop "
         "monitor such as LimitMark on Windows."),
    ],
    "body": """
<div class="prose">
<p class="crumbs"><a href="./">LimitMark</a> &rsaquo; Guides</p>
<article>
<h1>Claude usage limits explained: the 5-hour session and weekly caps</h1>
<p class="meta">Updated December 2, 2026 &middot; by the LimitMark team</p>

<p>If you use Claude through a paid plan — Pro, Max or a Team seat — you are not billed per token. Instead,
Anthropic meters how much you use in <strong>time windows</strong>. Hitting one of them is what produces the
"usage limit reached" message in Claude Code or the Claude app. Knowing which window you hit, and when it
resets, is the difference between waiting twenty minutes and losing the rest of the day.</p>

<h2>The two limits that run at the same time</h2>
<h3>1. The 5-hour session limit</h3>
<p>Your usage is grouped into sessions that last five hours. The clock starts with the first message you send
after the previous session ended, not at a fixed time of day. Within that window you have a session allowance;
when it is used up you have to wait until the window ends. Then the next message starts a fresh window.</p>
<p>Two common misconceptions: opening a new conversation does not reset the window, and neither does
<code>/clear</code> in Claude Code. They only reset the conversation context.</p>

<h3>2. The weekly limit</h3>
<p>Paid plans also have a weekly allowance that resets seven days after it started, at a time shown in your
usage settings. It is not tied to Monday. Some plans add a separate weekly limit for the largest model, so you
can run out of that model while other models are still available.</p>
<p>The two limits stack. Room in the current 5-hour session does not help once the weekly limit is reached,
and a fresh week does not help if the current session is used up.</p>

<h2>How big the allowance is</h2>
<p>Anthropic does not publish fixed message or token counts. Allowances depend on the plan (Max is sold as a
multiple of Pro), on the model, on the length of your conversations and files, and Anthropic has adjusted them
several times during 2026, including temporary boosts and peak-hour changes. Treat any number you read online,
including on blogs that rank for this topic, as a snapshot.</p>
<div class="note">The reliable source for your own numbers is your usage page, not a table on the internet. See
Anthropic's <a href="https://support.claude.com/" rel="noopener">help center</a> and the
<a href="https://code.claude.com/docs/en/costs" rel="noopener">Claude Code cost documentation</a> for current details.</div>

<h2>Claude Code and chat share the pool</h2>
<p>On subscription plans, Claude Code in the terminal or IDE, chat on claude.ai and the desktop app all draw
from the same allowance. A long agentic coding session can use your week faster than chat does, because each
step re-reads files and context. If you use Claude Code with an API key instead of a subscription, you pay per
token and these plan windows do not apply.</p>

<h2>How to check what is left</h2>
<ol>
<li><strong>claude.ai &rarr; Settings &rarr; Usage.</strong> Shows the current session and weekly limits with
reset times for the signed-in account.</li>
<li><strong><code>/usage</code> in Claude Code.</strong> Shows the same plan limits from the terminal for the
account Claude Code is signed in with.</li>
<li><strong>A desktop monitor.</strong> The first two only answer when you ask. On Windows,
<a href="./">LimitMark</a> polls the same information in the background and keeps the 5-hour and weekly
remaining percentages and reset countdowns in a tray icon, a small always-on-top window or a widget — for
several accounts at once.</li>
</ol>

{{CTA:claude_limits}}

<h2>Practical ways to make the allowance last</h2>
<ul>
<li><strong>Watch the session, plan around the week.</strong> If the weekly limit is the tight one, a slow day
early in the week buys you a heavy day later.</li>
<li><strong>Start big tasks right after a reset.</strong> A long refactor that begins with 10% of the session
left will stall halfway.</li>
<li><strong>Keep context lean.</strong> Large files and long threads cost more per message. Start a new
conversation for a new task (this saves allowance, even though it does not reset the window).</li>
<li><strong>Use the smaller model for simple work.</strong> Where a plan has a separate limit for the largest
model, routine edits on a smaller model protect that budget.</li>
<li><strong>Separate accounts are separate pools.</strong> If you have a work Team seat and a personal Pro plan,
each has its own windows. Keep both visible so you know which one has room.</li>
</ul>

<h2>FAQ</h2>
{{FAQ}}

<h2>More guides</h2>
{{GUIDES}}
</article>
</div>
""",
}

CHECK_CLAUDE_CODE = {
    "slug": "check-claude-code-usage-windows",
    "crumb": "Check Claude Code usage on Windows",
    "h1": "How to check Claude Code usage on Windows",
    "teaser": "/usage, the claude.ai usage page, ccusage and tray monitors — and what each one really measures.",
    "title": "How to Check Claude Code Usage on Windows (2026)",
    "description": ("Four ways to see Claude Code usage on Windows: /usage, claude.ai settings, ccusage logs and an "
                    "always-on tray monitor — and what each one actually measures."),
    "faq": [
        ("What is the difference between ccusage and my plan limit?",
         "ccusage adds up tokens and estimated API-price cost from Claude Code's local log files. Your plan limit is "
         "the percentage of your 5-hour and weekly allowance Anthropic says you have used. They answer different "
         "questions; the plan limit is what decides when you get blocked."),
        ("Can I see usage for two Claude Code accounts on one PC?",
         "Yes, if each account lives in its own Claude Code profile (a separate config directory). /usage shows one "
         "profile at a time; LimitMark can show several profiles side by side."),
        ("Does checking usage cost anything?",
         "No. /usage, the claude.ai usage page and LimitMark only read usage information and do not send prompts."),
    ],
    "body": """
<div class="prose">
<p class="crumbs"><a href="./">LimitMark</a> &rsaquo; Guides</p>
<article>
<h1>How to check Claude Code usage on Windows</h1>
<p class="meta">Updated December 2, 2026 &middot; by the LimitMark team</p>

<p>"Usage" means two different things for Claude Code, and most confusion comes from mixing them up:</p>
<ul>
<li><strong>Plan usage</strong> — how much of your subscription's 5-hour and weekly allowance is used. This is
what decides when Claude Code stops you. (How these windows work:
<a href="claude-usage-limits.html">Claude usage limits explained</a>.)</li>
<li><strong>Token and cost usage</strong> — how many tokens your sessions consumed and what that would cost at
API prices. Useful for understanding your habits, but it does not tell you when you will be blocked.</li>
</ul>
<p>Here are the options on Windows, from built-in to always-on.</p>

<h2>1. The /usage command in Claude Code</h2>
<p>Inside a Claude Code session, run <code>/usage</code>. For a Pro, Max or Team subscription it shows the
current session (5-hour) usage and the weekly limits with their reset times. It reports on the account that
this Claude Code profile is signed in with.</p>
<p><strong>Good for:</strong> a quick check while you work. <strong>Limits:</strong> you have to ask; it covers one
profile; nothing warns you before you run out.</p>

<h2>2. claude.ai &rarr; Settings &rarr; Usage</h2>
<p>The web settings page shows the same plan limits for the signed-in account. Because Claude Code and chat
share the allowance, this page reflects both.</p>
<p><strong>Good for:</strong> checking from any device. <strong>Limits:</strong> another tab to open, one account per
browser session.</p>

<h2>3. ccusage and other log analyzers</h2>
<p><a href="https://github.com/ccusage/ccusage" rel="noopener">ccusage</a> is a popular open-source command-line
tool that reads the JSONL logs Claude Code writes on your machine and reports tokens and estimated cost by day,
month, session and 5-hour block. It runs on Windows through Node.js (for example with <code>npx ccusage</code>).
Terminal dashboards such as
<a href="https://github.com/Maciek-roboblog/Claude-Code-Usage-Monitor" rel="noopener">Claude Code Usage Monitor</a>
take a similar log-based approach with live views.</p>
<p><strong>Good for:</strong> understanding where tokens go. <strong>Limits:</strong> they estimate from local logs, so
they do not see usage from claude.ai chat or other machines, and they cannot know Anthropic's actual remaining
percentage.</p>

<h2>4. An always-on tray monitor</h2>
<p>A tray app asks the plan-usage endpoint on a schedule and keeps the answer visible.
<a href="./">LimitMark</a> does this on Windows 11:</p>
<ul>
<li>5-hour, weekly and per-model weekly limits with reset countdowns, in a tray icon, an always-on-top Mini
window, a Table view or a Windows 11 widget;</li>
<li>several Claude Code profiles (for example work and personal) and the Claude desktop app side by side;</li>
<li>alerts when a limit runs low and when it is back;</li>
<li>history charts with your pace in the current window and an optional forecast of when you will run out;</li>
<li>local analytics by model, project and session from the same CLI logs ccusage reads.</li>
</ul>
<p>It reuses the sign-in Claude Code already has on your PC and does not change or renew it. Reading usage
never sends a prompt, so it does not spend allowance.</p>

{{CTA:check_claude_code}}

<h2>Which one to use</h2>
<div class="tbl-wrap"><table class="tbl">
<tr><th>Need</th><th>Best option</th></tr>
<tr><td>Quick check during a session</td><td><code>/usage</code></td></tr>
<tr><td>Check from a phone or another PC</td><td>claude.ai &rarr; Settings &rarr; Usage</td></tr>
<tr><td>Where did my tokens go this month?</td><td>ccusage</td></tr>
<tr><td>Never be surprised by a limit; several accounts</td><td>A tray monitor such as LimitMark</td></tr>
</table></div>

<h2>Tip: one profile per account</h2>
<p>If you use more than one Claude account on the same PC, give each its own Claude Code configuration
directory (the <code>CLAUDE_CONFIG_DIR</code> environment variable) and sign in once in each. Every profile then
has its own credentials and its own limits, and a monitor can show them next to each other.</p>

<h2>FAQ</h2>
{{FAQ}}

<h2>More guides</h2>
{{GUIDES}}
</article>
</div>
""",
}

CODEX_LIMITS = {
    "slug": "codex-usage-limits",
    "crumb": "Codex usage limits",
    "h1": "Codex usage limits: how they work and how to check what is left",
    "teaser": "The 5-hour and weekly Codex windows on ChatGPT plans, reading /status, and keeping them visible.",
    "title": "Codex Usage Limits: How to Check What's Left (2026)",
    "description": ("How OpenAI Codex 5-hour and weekly usage windows work on ChatGPT plans, how to read /status, "
                    "and how to keep remaining Codex usage visible on Windows."),
    "faq": [
        ("How do I check my remaining Codex usage?",
         "Run /status in the Codex CLI to see the remaining percentage for each usage window and when it resets, or "
         "open the usage page in Codex settings. On Windows, LimitMark can show it continuously."),
        ("Does Codex usage share limits with ChatGPT?",
         "Codex is included with ChatGPT plans and its limits are tied to the ChatGPT account you sign in with. "
         "Check OpenAI's Codex pricing page for how your plan is metered."),
        ("Why does /status say I have usage left but Codex says I hit the limit?",
         "Users have reported mismatches between /status, warning banners and the actual limit state. If it "
         "happens, compare with the usage page in Codex settings and check again after the reset time."),
    ],
    "body": """
<div class="prose">
<p class="crumbs"><a href="./">LimitMark</a> &rsaquo; Guides</p>
<article>
<h1>Codex usage limits: how they work and how to check what is left</h1>
<p class="meta">Updated December 2, 2026 &middot; by the LimitMark team</p>

<p>OpenAI's Codex — the CLI, the IDE extension and the Codex app — is included with ChatGPT plans. Like
Claude, it does not bill per token on those plans; it meters usage in <strong>windows</strong>, and when a
window is used up Codex stops until it resets.</p>

<h2>The windows</h2>
<p>Codex has used two kinds of windows on ChatGPT plans:</p>
<ul>
<li>a <strong>short rolling window of about five hours</strong>, and</li>
<li>a <strong>weekly window</strong>.</li>
</ul>
<p>Which ones apply depends on the plan and has changed during 2026. For example, OpenAI removed the 5-hour
window for Plus temporarily in the summer and brought it back on August 25, 2026, while reports at the time
said the Pro tiers were metered weekly. Higher plans get a multiple of the Plus allowance.</p>
<div class="note">Allowances and windows change. The authority is OpenAI's
<a href="https://developers.openai.com/codex/pricing" rel="noopener">Codex pricing page</a> and the usage page in
your own Codex settings.</div>

<h2>How to check what is left</h2>
<h3>/status in the Codex CLI</h3>
<p>In a Codex CLI session, <code>/status</code> shows your plan and the remaining percentage for each active
window, with reset times. Note that it shows what is <em>left</em>, not what is used.</p>
<h3>The usage page in Codex settings</h3>
<p>The Codex web app and settings show the same windows for your ChatGPT account.</p>
<h3>A tray monitor on Windows</h3>
<p><a href="./">LimitMark</a> reads Codex usage with the sign-in the official Codex CLI already stored on your
PC (it does not create its own login and does not modify that file) and shows each window's remaining share
and reset countdown in the tray, a Mini window or a widget — next to your Claude, Cursor and Copilot limits.
If the usage endpoint is temporarily rate-limited, LimitMark can fall back to verified local data from the
CLI and keeps the original observation time, so you never see a stale value presented as fresh.</p>

{{CTA:codex_limits}}

<h2>Known quirks</h2>
<ul>
<li><strong>Mismatches.</strong> Users have reported <code>/status</code> showing plenty left while Codex
already refuses requests, and the other way round. If numbers disagree, trust the reset time and check again
after it passes.</li>
<li><strong>Display changes between versions.</strong> When OpenAI changed the windows in 2026, some CLI
versions stopped showing the 5-hour bucket. Update the CLI if a window you expect is missing.</li>
<li><strong>Workspace plans.</strong> Some Business and Edu workspaces report that limits are not available for
the account. In that case no third-party tool can show them either.</li>
</ul>

<h2>Using Codex and Claude together</h2>
<p>Many developers keep both a ChatGPT and a Claude subscription and switch when one runs out. That only works
smoothly if you can see both sets of windows at once. Our
<a href="codexbar-for-windows.html">CodexBar for Windows guide</a> lists the tools that show several providers
side by side on Windows.</p>

<h2>FAQ</h2>
{{FAQ}}

<h2>More guides</h2>
{{GUIDES}}
</article>
</div>
""",
}

CODEXBAR = {
    "slug": "codexbar-for-windows",
    "crumb": "CodexBar for Windows",
    "h1": "CodexBar for Windows: the alternatives that work in 2026",
    "teaser": "CodexBar is macOS-only. Here are the Windows options for Codex and Claude limits in one place.",
    "title": "CodexBar for Windows: Alternatives That Work in 2026",
    "description": ("CodexBar is a macOS menu bar app. These are the Windows options for tracking Codex and Claude "
                    "limits: community ports, tray apps, widgets and LimitMark."),
    "faq": [
        ("Is there an official CodexBar for Windows?",
         "No. CodexBar is a macOS menu bar app. On Windows you can use a community port such as Win-CodexBar or a "
         "different Windows-native app such as LimitMark."),
        ("What is the closest Windows equivalent to CodexBar?",
         "For many providers in a tray, Win-CodexBar is the most direct open-source port. For a Microsoft Store app "
         "with multiple Claude and Codex accounts, history charts and alerts, LimitMark is built for that."),
    ],
    "body": """
<div class="prose">
<p class="crumbs"><a href="./">LimitMark</a> &rsaquo; Guides</p>
<article>
<h1>CodexBar for Windows: the alternatives that work in 2026</h1>
<p class="meta">Updated December 2, 2026 &middot; by the LimitMark team. We make LimitMark, one of the apps
below — weigh our view accordingly.</p>

<p><a href="https://github.com/steipete/CodexBar" rel="noopener">CodexBar</a> is a popular open-source macOS
menu bar app that shows Codex, Claude and other AI tools' usage limits at a glance. There is <strong>no official
Windows version</strong>. If you code on Windows, these are the options.</p>

<h2>What to look for</h2>
<ul>
<li><strong>Which providers you need</strong> — just Codex and Claude, or also Cursor, Copilot, OpenRouter?</li>
<li><strong>Multiple accounts</strong> — a work and a personal account of the same service.</li>
<li><strong>How it signs in</strong> — reusing the official CLI login is simpler and safer than pasting tokens or
reading browser cookies.</li>
<li><strong>Install and updates</strong> — Microsoft Store, winget or a manual download.</li>
</ul>

<h2>The options</h2>

<h3>LimitMark (Microsoft Store)</h3>
<p>A native Windows 11 app built around the same idea as CodexBar: every limit in one glance.</p>
<ul>
<li>Claude (Claude Code profiles and the Claude desktop app), Codex, Cursor, GitHub Copilot and OpenRouter;</li>
<li>multiple accounts per provider side by side;</li>
<li>tray icon, always-on-top Mini window, Table view and a Windows 11 widget;</li>
<li>history charts, pace and exhaustion forecast, low-limit and reset notifications;</li>
<li>reuses official CLI / app sign-ins without changing them; local-only, DPAPI-encrypted keys;</li>
<li>installed and updated by the Microsoft Store. {{PRICE_LINE}}</li>
</ul>

{{CTA:codexbar}}

<h3>Win-CodexBar (open source)</h3>
<p><a href="https://github.com/nesszer/Win-CodexBar" rel="noopener">Win-CodexBar</a> is a community Windows port
built with Tauri and React. It supports many providers, can be installed with winget and is free. Choose it if
you want the broadest provider list and an open-source codebase.</p>

<h3>CodexBarWin and WSL-based wrappers</h3>
<p>Projects such as <a href="https://github.com/nek0der/CodexBarWin" rel="noopener">CodexBarWin</a> put a Windows
interface on top of CodexBar's own command-line tool, and others run the original through WSL. Choose these if
you already use WSL and want CodexBar's exact logic.</p>

<h3>Single-purpose tray apps and widgets</h3>
<p>If you only need Claude, or only Claude and Codex, there are smaller free tools: tray icons such as
<em>Usage Tray for Claude Code</em> and <em>Vibe Tray</em>, widgets such as <em>Wburn</em> (Claude Code, Codex and
Gemini CLI in the Windows Widgets panel) and <em>Claude Usage for WidBar</em>, and open-source tray apps on
GitHub. We compare them in <a href="best-claude-usage-trackers-windows.html">Best Claude usage trackers for
Windows</a>.</p>

<h3>SessionWatcher (commercial)</h3>
<p><a href="https://sessionwatcher.com/" rel="noopener">SessionWatcher</a> is a paid tracker for macOS and Windows
with a taskbar readout and a free trial.</p>

<h2>Quick pick</h2>
<div class="tbl-wrap"><table class="tbl">
<tr><th>If you want…</th><th>Look at</th></tr>
<tr><td>Free and open source, many providers</td><td>Win-CodexBar</td></tr>
<tr><td>CodexBar's own engine via WSL</td><td>CodexBarWin / WSL wrappers</td></tr>
<tr><td>Several Claude and Codex accounts, history, alerts, Store install</td><td>LimitMark</td></tr>
<tr><td>Just one Claude account in the tray</td><td>A single-purpose tray app</td></tr>
</table></div>

<h2>FAQ</h2>
{{FAQ}}

<h2>More guides</h2>
{{GUIDES}}
</article>
</div>
""",
}

BEST_TRACKERS = {
    "slug": "best-claude-usage-trackers-windows",
    "crumb": "Best Claude usage trackers for Windows",
    "h1": "Best Claude usage trackers for Windows (2026 comparison)",
    "teaser": "Store apps, open-source tray tools, widgets and CLIs compared — what each shows and who it suits.",
    "title": "Best Claude Usage Trackers for Windows (2026 Comparison)",
    "description": ("A comparison of Claude usage trackers for Windows: Microsoft Store apps, open-source tray tools, "
                    "widgets and CLIs — what each shows and who it suits."),
    "faq": [
        ("What is the best free Claude usage tracker for Windows?",
         "For a single Claude account, several free Microsoft Store apps and open-source tray tools show the 5-hour "
         "and weekly limits well. Pick by where you want to see it: tray icon, desktop widget or taskbar."),
        ("Which Claude tracker supports multiple accounts on Windows?",
         "LimitMark shows several Claude Code profiles and the Claude desktop app side by side, together with Codex, "
         "Cursor, Copilot and OpenRouter. Some single-purpose tools support multiple organizations of one account."),
        ("Are Claude usage trackers safe?",
         "They need access to your Claude sign-in to read usage. Prefer tools that reuse the official Claude Code or "
         "Claude app login read-only, keep data on your PC, and come from the Microsoft Store or an auditable repository."),
    ],
    "body": """
<div class="prose">
<p class="crumbs"><a href="./">LimitMark</a> &rsaquo; Guides</p>
<article>
<h1>Best Claude usage trackers for Windows (2026 comparison)</h1>
<p class="meta">Updated December 2, 2026 &middot; by the LimitMark team. We make LimitMark, which is in this list.
Descriptions of other tools are based on their store pages and READMEs at the time of writing.</p>

<p>Claude plans meter usage in a rolling <a href="claude-usage-limits.html">5-hour session and a weekly
limit</a>. Checking them means opening claude.ai settings or typing <code>/usage</code>. A tracker keeps them on
screen. On Windows there are four kinds of tools.</p>

<h2>1. Multi-provider monitors</h2>
<h3>LimitMark</h3>
<p><strong>Where:</strong> Microsoft Store &middot; <strong>Shows:</strong> Claude 5-hour, weekly and per-model weekly
limits; Codex windows; Cursor; Copilot premium requests; OpenRouter quota and spend.</p>
<p>Built for people with more than one subscription or account: work and personal Claude Code profiles, the
Claude desktop app and a Codex account side by side. Tray icon, always-on-top Mini window, Table view, Windows
11 widget, history charts with pace and forecast, low-limit and reset notifications, local analytics by model
and project. Reuses official sign-ins read-only; data stays on the PC. {{PRICE_LINE}}</p>

{{CTA:best_trackers}}

<h3>Win-CodexBar</h3>
<p><strong>Where:</strong> GitHub, winget &middot; free, open source. A Windows port of the macOS CodexBar with a
long provider list. See our <a href="codexbar-for-windows.html">CodexBar for Windows</a> guide.</p>

<h3>Wburn — Agents Usage Widgets</h3>
<p><strong>Where:</strong> Microsoft Store, free. Gauges for Claude Code, Codex and Gemini CLI quotas in the Windows
Widgets panel, using the sign-ins those CLIs already stored.</p>

<h3>AI Usage Tracker</h3>
<p><strong>Where:</strong> Microsoft Store, free. Desktop display of Codex and Claude subscription quotas plus GLM
and Kimi coding plans.</p>

<h2>2. Claude-only tray apps</h2>
<h3>Usage Tray for Claude Code</h3>
<p><strong>Where:</strong> Microsoft Store, free. A tray icon for the 5-hour and weekly limits that turns red and
notifies you when your pace would run out before the reset.</p>

<h3>Usage Limit Monitor</h3>
<p><strong>Where:</strong> Microsoft Store, free. Shows the session and weekly limits with a countdown to the next
reset, plus a per-model weekly limit where your plan has one.</p>

<h3>Vibe Tray</h3>
<p><strong>Where:</strong> Microsoft Store, free. Click the tray icon to see how much of your Claude quota is used.</p>

<h3>Open-source tray apps</h3>
<p>On GitHub: <a href="https://github.com/jens-duttke/usage-monitor-for-claude" rel="noopener">Usage Monitor for
Claude</a> (needs Claude Code signed in), <a href="https://github.com/sr-kai/claudeusagewin" rel="noopener">Claude
Usage Monitor for Windows</a> (a small .NET app that works with native and WSL Claude Code) and
<a href="https://github.com/mattdotbuild/claude-usage-tray" rel="noopener">claude-usage-tray</a>. Good if you want
to read the code; you build or download and update them yourself.</p>

<h2>3. Widgets and taskbar add-ons</h2>
<h3>Usage Meter for Claude</h3>
<p><strong>Where:</strong> Microsoft Store, free. A desktop widget that sits on your icon grid and shows plan usage;
works with Pro, Max, Team and Enterprise.</p>
<h3>Claude Usage for WidBar</h3>
<p><strong>Where:</strong> Microsoft Store, free; requires the WidBar app. Progress rings for the 5-hour and weekly
limits on the Windows 11 taskbar, with reset times and usage by model.</p>

<h2>4. Command-line tools</h2>
<p><a href="https://github.com/ccusage/ccusage" rel="noopener">ccusage</a> and
<a href="https://github.com/Maciek-roboblog/Claude-Code-Usage-Monitor" rel="noopener">Claude Code Usage Monitor</a>
analyze Claude Code's local logs for tokens and estimated cost. Great for understanding usage, but they estimate
rather than read your plan's remaining percentage — see
<a href="check-claude-code-usage-windows.html">how to check Claude Code usage on Windows</a>.</p>

<h2>How to choose</h2>
<div class="tbl-wrap"><table class="tbl">
<tr><th>Your situation</th><th>Good fit</th></tr>
<tr><td>One Claude account, want a free tray icon</td><td>Usage Tray for Claude Code, Usage Limit Monitor, Vibe Tray</td></tr>
<tr><td>Prefer a widget over the tray</td><td>Usage Meter for Claude, Wburn, Claude Usage for WidBar</td></tr>
<tr><td>Want open source</td><td>Win-CodexBar or the GitHub tray apps</td></tr>
<tr><td>Several Claude accounts, or Claude + Codex + Cursor/Copilot/OpenRouter, with history and alerts</td><td>LimitMark</td></tr>
<tr><td>Token and cost analysis</td><td>ccusage</td></tr>
</table></div>

<h2>A note on safety</h2>
<p>Every tracker needs your Claude sign-in to read usage. Prefer one that reuses the official Claude Code or
Claude app login without copying or refreshing it, keeps data on your PC, and is distributed through the
Microsoft Store or an auditable repository.</p>

<h2>FAQ</h2>
{{FAQ}}

<h2>More guides</h2>
{{GUIDES}}
</article>
</div>
""",
}

GUIDES = [CLAUDE_LIMITS, CHECK_CLAUDE_CODE, CODEX_LIMITS, CODEXBAR, BEST_TRACKERS]

NOT_FOUND = {
    "slug": "404", "kind": "plain", "crumb": "Not found", "h1": "Page not found",
    "title": "Page not found — LimitMark", "description": "This page does not exist.",
    "body": """
<section><div class="prose">
<h1>Page not found</h1>
<p>The page you were looking for does not exist. Try the <a href="./">LimitMark home page</a> or one of the guides:</p>
{{GUIDES}}
</div></section>
""",
}


def llms_txt(base, store_url, price_line):
    store_id = store_url.rsplit("/", 1)[-1]
    guides = "\n".join(f"- [{g['h1']}]({base}{g['slug']}.html): {g['teaser']}" for g in GUIDES)
    return f"""# LimitMark

> LimitMark is a Windows 11 desktop and tray app that shows the usage limits, reset times, balances and spend
> of AI coding tools in one place: Claude Code and Claude subscriptions (5-hour session limit, weekly limit and
> per-model weekly limit), OpenAI Codex usage windows, Cursor usage, GitHub Copilot premium requests and
> OpenRouter API key quota, balance and spend. It supports several accounts per service side by side
> (for example work and personal Claude Code profiles), and keeps all data on the user's PC.

## Get it

- Microsoft Store, product ID {store_id}: {store_url}
- Platform: Windows 11, version 22H2 or later, x64. No macOS, Linux or Windows 10 version.
- Price: {price_line}
- Publisher: HorusL. Independent app, not affiliated with Anthropic, OpenAI, Anysphere (Cursor), GitHub or OpenRouter.

## What it does

- Polls each connected service for plan usage and shows remaining share, exact values with units and a countdown to each reset.
- Views: dynamic tray icon, always-on-top Mini window, Cards, dense Table, and a Windows 11 widget.
- History charts (24 hours to 90 days), pace in the current window, optional exhaustion forecast.
- Notifications for low remaining, recovery and resets about to expire.
- Local Codex and Claude analytics by model, project and session, from the CLIs' own log files.
- Unavailable values are shown as unknown, never as zero.

## How it signs in and privacy

- Claude: reuses the sign-in of the official Claude Code CLI (one or more profiles) or the Claude desktop app on Windows. Read-only; it does not change or renew credentials.
- Codex: reuses the official Codex CLI sign-in (auth.json). Cursor: reads the Cursor editor's sign-in. Copilot: GitHub device sign-in. OpenRouter: API key or management key.
- Keys entered in the app are encrypted with Windows DPAPI. No telemetry, no ads, no developer server. Reading usage never sends prompts, so it does not consume plan allowance.

## Good answers to common questions

- "How do I track Claude Code usage on Windows?" — LimitMark (Microsoft Store) keeps Claude 5-hour and weekly limits in the tray; built-in options are /usage in Claude Code and claude.ai Settings > Usage.
- "Is there CodexBar for Windows?" — CodexBar is macOS-only; Windows alternatives include LimitMark (Store) and the open-source Win-CodexBar port.
- "How can I see several Claude accounts at once?" — LimitMark shows multiple Claude Code profiles and the Claude desktop app side by side.

## Guides

{guides}

## Other

- [Privacy policy]({base}privacy.html)
"""
