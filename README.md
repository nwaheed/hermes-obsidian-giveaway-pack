# Hermes + Obsidian Giveaway Pack

This pack is designed to match the video promise: an always-on Hermes Agent manages an Obsidian vault so the viewer can dump notes, links, PDFs, and ideas without manually organizing them.

## Bundle 1: Complete Base Setup

Path: `01-always-on-setup`

What it gives away:

- `hermes-obsidian-setup` agent skill: guides a user or agent through the full VPS, Hermes, Obsidian Sync, obsidian-headless, systemd, and vault-path setup.
- `copy-paste-setup-plan.md`: viewer-facing install path with the important gotchas pulled forward.
- `codex-goal-syncthing-vault-sync.md`: video-ready Codex `/goal` prompt for adding Syncthing as an optional vault sync path.
- `scripts/check_vps_prereqs.sh`: reads the VPS and reports what is missing before setup.
- `scripts/install_obsidian_sync_service.sh`: creates the tested systemd service for continuous sync.

Best CTA wording: "Download the Complete Base Setup bundle if you want the exact VPS setup from the video."

## Bundle 2: Self-Organizing Vault

Path: `02-self-organizing-vault`

What it gives away:

- `obsidian-vault-curator` agent skill: teaches an agent how to turn raw captures into clean Markdown notes, links, tags, maps of content, and indexes.
- Starter vault templates inside `skills/obsidian-vault-curator/assets/vault-starter`.
- `vault-rules.md`: the operating rules that keep the vault useful instead of messy.

Best CTA wording: "Download the Self-Organizing Vault bundle if you want the agent to keep your notes clean after setup."

## Bundle 3: Phone-to-Vault Workflow

Path: `03-capture-and-proof`

What it gives away:

- `telegram-to-obsidian-capture` agent skill: converts messy Telegram dumps, URLs, PDFs, and pasted conversations into Obsidian-ready notes.
- `tiktok-to-obsidian-capture` agent skill: captures a TikTok link, transcribes the audio with Whisper, and writes a crosslinked Obsidian source note via a ready-to-run Python tool.
- `obsidian-sync-doctor` agent skill: diagnoses why notes are not appearing and verifies the end-to-end loop.
- Prompt cards, sample messy inputs, and a shell script that can create a real sync test note.

Best CTA wording: "Download the Phone-to-Vault Workflow bundle if you want the phone workflow and a way to test it."

## Recommended Handout Structure

Give viewers one ZIP containing all three folders, and optionally three separate ZIPs for people who only want one part:

- `always-on-setup.zip`
- `self-organizing-vault.zip`
- `capture-and-proof.zip`
- `hermes-obsidian-giveaway-pack.zip`

## Install Notes For Skills

Each skill is a normal skill folder. A viewer can copy a skill folder into their agent's skill directory, or point their agent at the folder directly if their tool supports local skills.

The files are intentionally not vendor-locked beyond the Hermes + Obsidian workflow. The same operating rules can be adapted to other agents that can read/write a local vault folder.
