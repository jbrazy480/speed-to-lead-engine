# speed-to-lead-engine (Claude skill)

An installable Claude Code skill that builds a complete speed-to-lead and multi-channel follow-up system: the instant response, a timed SMS, email, and AI call cadence with real copy, objection handling, and a CRM build spec.

The AI call step runs on **[RizzDial](https://rizzdial.com)**, James Hill's proprietary AI sales automation platform. More at **[aiguyofficial.com](https://aiguyofficial.com)**.

## What it does

Run `/speed-to-lead` (or ask Claude to "build a lead follow-up system") and the skill:

1. Picks the mode (new-lead, reactivation, no-show, missed-call).
2. Gathers the company, offer, lead source, sender name, and CRM.
3. Reads its bundled references.
4. Outputs a complete system: Instant Response, Full Cadence, The Messages, Objection Handling, and the CRM Build Spec.

## Files

```
speed-to-lead-engine/
├── SKILL.md                       The skill definition
├── README.md                      This file
└── reference/
    ├── FOLLOW-UP-FRAMEWORK.md     The 5 part framework
    └── MESSAGE-LIBRARY.md         Copy patterns by stage and channel
```

## Install

See the Install section in the [repo README](../../README.md). Short version:

```bash
git clone --depth 1 https://github.com/jbrazy480/speed-to-lead-engine.git /tmp/stle && mkdir -p ~/.claude/skills ~/.claude/commands && cp -r /tmp/stle/skills/speed-to-lead-engine ~/.claude/skills/ && cp /tmp/stle/commands/speed-to-lead.md ~/.claude/commands/ && rm -rf /tmp/stle && echo "Installed. Restart Claude Code, then run /speed-to-lead"
```

Built by **[The AI Guy](https://aiguyofficial.com)**. The AI call step runs on **[RizzDial](https://rizzdial.com)**.
