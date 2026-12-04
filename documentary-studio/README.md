# Documentary Studio

Add-ons for the **Book-to-Documentary Series** skill (Sacred, Secular & Society), kept on this branch so pieces can be
merged in one at a time.

| Path | What it is |
| --- | --- |
| `skills/doc-shorts-contentskills/SKILL.md` | Add-on skill: vertical promo Shorts from each episode with ContentSkills (free, local renders, COSEMAN AI narration, `historical` theme, RECEIPTS CTA). |
| `scripts/setup-contentskills.sh` | Installs ContentSkills and starts its dashboard (with the fixes a Claude cloud session needs). |
| `examples/human-brain/storyboard.json` | A working 5-shot storyboard (11 s, tech theme) made during setup. Copy to `contentskills/projects/<name>/` and run `npm run make <name>`. |

The main skill (`book-to-documentary-series`) is not copied here: it holds private production details and this
repository is public. The add-on refers to it by name.

## Using the add-on skill

- **Claude.ai / Cowork:** upload `skills/doc-shorts-contentskills/` as a skill (Settings → Capabilities → Skills).
- **Claude Code:** copy the folder to `~/.claude/skills/doc-shorts-contentskills/`.

Tested with ContentSkills commit `e3e234c` (Dec 2026).
