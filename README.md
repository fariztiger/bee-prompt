# STRATA Prompt Studio

A free, general-purpose, browser-only prompt builder. No API key, subscriptions, model calls, external libraries, or build dependencies.

## Start here

Open **index.html** in a modern browser. It works without an internet connection when opened as a downloaded file. Browser storage and clipboard behavior can vary for file URLs; HTTPS hosting gives more consistent behavior. This version does not install a service worker, so an ordinary hosted URL is not guaranteed to reload while offline. Download the HTML for offline use.

For a local server (optional):

```sh
python -m http.server 8090 --bind 0.0.0.0
```

Visit http://localhost:8090.

## Deploy using GitHub → Vercel

1. Extract the ZIP. Upload **index.html** to the root of a GitHub repository. Upload the extracted file, not the ZIP.
2. Import that repository into Vercel as a new project. A separate project avoids replacing your existing WASP dashboard.
3. Set Framework Preset to **Other**.
4. Set Root Directory to the folder containing index.html. Leave it at the repository root if the file is at the root.
5. Override the Build Command and leave it **empty**. No install command or environment variables are required.
6. Set Output Directory to **.** (a single dot).
7. Deploy, wait for Ready, then use Visit on that deployment.

Only index.html is needed in the deployed site. The full package includes readable source and test files for future edits. A deployment-ready vercel.json is also included; keep it alongside index.html if using it. No deployment to your account has been performed by this assistant.

## Features

- Seven task types: research, build/code, writing, analysis, planning, learning, and custom.
- Eight editable starter templates, searchable by category and keywords.
- Goal, context, audience, constraints, reference inputs, acceptance criteria, examples, tone, and depth controls.
- Optional evidence/uncertainty guidance, clarification rules, verification checks, and tool/authorization boundaries.
- Markdown, XML, and plain text prompt markup. JSON is an instruction for the receiving AI's answer, not a claim that the prompt itself is JSON.
- Editable generated output; rebuild warnings protect direct edits.
- Copy, .txt download, local draft autosave, up to 50 saved prompts, update/duplicate/delete, search, JSON backup and import.
- Responsive layout and keyboard shortcut: Ctrl/Cmd+Enter builds from the current brief.

## How the engine works

The deterministic engine combines your brief with task-specific role, approach, output, grounding, and review sections. The same settings produce the same prompt. It does not semantically understand the brief, call an LLM, research current information, run code, execute tests on your task, or automatically improve based on response quality.

No prompt can guarantee correctness or the best performance across every model. Review the prompt and evaluate the actual answer. The coverage checklist measures filled fields and selected safeguards, not quality. Token counts are approximate character-based estimates.

## Privacy and persistence

The app contains no analytics, third-party scripts, fonts, or API calls. Hosts can log page requests. Copying a prompt into an AI service shares it with that service.

Drafts and saves use localStorage for this browser profile and origin. It is not encrypted and is not cloud-synced. Browser cleanup, incognito mode, storage quotas, or changing domains can remove or separate data. Export backups before moving domains/devices. Backups contain plain-text prompt content; keep them private. Never include secrets or sensitive personal information.

If local storage is blocked or full, the app shows a warning and keeps the work in memory for the session. Export/download before closing. Imports merge into current saves without replacing them and assign fresh IDs. Backups must use version 1, contain at most 50 valid records, be under 25 MB, and fit the 50-prompt local limit.

## Source files and rebuilding

- index.html — self-contained deployable app; no adjacent files required.
- engine.js — deterministic assembly logic and starter templates.
- ui.js — interface, persistence, editing, and import/export behavior.
- shell.html — styled UI source with two script placeholders.
- build.py — combines the three source files into index.html.
- test-engine.js — functional engine checks; requires Node only for development.
- test-results.txt — results from the delivered version.
- QA.md — observed browser checks and untested areas.
- vercel.json — static deployment configuration.

After editing source files:

```sh
python build.py
node test-engine.js
```

Editing engine.js, ui.js, or shell.html alone does not update the deployed app. Rebuild index.html and upload the new index.html.
