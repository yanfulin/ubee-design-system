# Ubee design system

The Ubee Interactive brand kit, packaged so any AI assistant can make **PowerPoint decks and HTML pages in Ubee style**: the official template, the logo, colours, fonts, the confidentiality footer, and ready-made builders.

> Internal and confidential. The template and logo are Ubee brand assets. Keep this repository private and share it only with Ubee colleagues.

![Sample deck made with the kit](examples/sample-deck-preview.png)

## What you get

| | |
|---|---|
| `skills/ubee-design/` | The skill (works in Claude, Codex, Gemini CLI and other tools that read Agent Skills) |
| `…/assets/templates/ubee-template.pptx` | Official 16:9 PowerPoint template |
| `…/assets/logo/` | Ubee logo, with and without the "let's make it easy" tagline, plus transparent versions |
| `…/tokens/tokens.json`, `ubee.css` | Colours, fonts, sizes and slide geometry for code and web |
| `…/scripts/ubee_pptx.py`, `ubee-pptxgenjs.js` | Deck builders for Python and Node |
| `…/html/` | Starter HTML page and 16:9 HTML slides |
| `dist/ubee-design-skill.zip` | The skill as one zip, for claude.ai and the Claude desktop app |
| `dist/ubee-design-prompt.md` | Everything as one text file, for assistants that only take a pasted prompt |
| `examples/` | Sample decks (`.pptx`) and a sample page, with preview images |

## Install

Pick the tool you use. The repository is `yanfulin/ubee-design-system` and it is private, so ask Rick to add you as a collaborator first. You also need a GitHub login on your computer (`gh auth login` or git credentials).

### Claude Code (recommended: plugin, gets updates)

```bash
claude plugin marketplace add yanfulin/ubee-design-system
claude plugin install ubee-design@ubee
```

Inside a Claude Code session you can also type `/plugin marketplace add yanfulin/ubee-design-system`, then `/plugin install ubee-design@ubee`. To update later: `claude plugin marketplace update ubee`.

Without the plugin system, copy the skill folder instead (see "Any tool, by copying" below).

### Claude on the web and the Claude desktop app

1. Download [`dist/ubee-design-skill.zip`](dist/ubee-design-skill.zip).
2. In Claude, open **Settings > Capabilities**, find **Skills**, and upload the zip. Code execution must be on.
3. Ask for "an Ubee deck about …". Claude picks up the skill by itself.

Team and Enterprise admins can upload the same zip once for the whole organization.

### Codex (CLI, IDE extension and app)

Codex reads skills from `~/.agents/skills`. From a clone of this repository:

```bash
sh install.sh codex                 # macOS / Linux
powershell -ExecutionPolicy Bypass -File install.ps1 codex   # Windows
```

Or ask Codex to fetch it with its built-in installer:
`$skill-installer install the ubee-design skill from https://github.com/yanfulin/ubee-design-system/tree/main/skills/ubee-design`

Restart Codex if the skill does not show up. Inside this repository, Codex also follows `AGENTS.md`.

### Gemini CLI

```bash
gemini extensions install https://github.com/yanfulin/ubee-design-system
```

That installs the skill plus `GEMINI.md` as an extension. Update it with `gemini extensions update ubee-design`. Alternatively run `sh install.sh codex`: Gemini CLI also reads `~/.agents/skills`. Gemini asks your permission the first time it uses the skill.

### Muse, ChatGPT, Copilot and other chat assistants

These cannot install a skill folder yet. Use the one-file version:

1. Open [`dist/ubee-design-prompt.md`](dist/ubee-design-prompt.md) and paste it into the chat, or attach it.
2. Say: "Use these Ubee design rules for everything I ask you to make in this chat."
3. For PowerPoint, also attach `ubee-template.pptx`. For HTML, attach `ubee.css` and the logo PNG.

Where the assistant has saved instructions or knowledge files (for example a custom GPT or a Copilot agent), put the same file there so you do not have to paste it every time.

### Any tool, by copying

```bash
git clone https://github.com/yanfulin/ubee-design-system.git
cd ubee-design-system
sh install.sh            # copies the skill to ~/.claude/skills and ~/.agents/skills
```

On Windows run `install.ps1` the same way. `install.sh gemini` copies to `~/.gemini/skills` if you use Gemini CLI without Codex.

## Use it

Just ask, for example:

- "Make a 10-slide Ubee deck on our Wi-Fi 7 gateway plan for the sales team."
- "Turn these notes into an Ubee one-pager in HTML."
- "Rebuild this deck on the Ubee template."

The skill tells the assistant to build on the real template, keep one logo, add the confidentiality footer, and check the rendered slides before handing them over.

### Building decks from your own code

```python
import sys; sys.path.insert(0, "skills/ubee-design/scripts")
from ubee_pptx import UbeeDeck            # pip install python-pptx
d = UbeeDeck()
d.title_slide("Deck title", "Presenter | Month Year")
d.bullets("Message-style title", ["Point", ("Sub point", 1)])
d.save("deck.pptx")
```

See `examples/build_sample_deck.py` and `examples/build_sample_deck.js` for every slide type.

## Brand basics

| | |
|---|---|
| Navy | `#093C4D` |
| Orange | `#F89D1B` |
| Gold (highlight only) | `#FFC20F` |
| Slide title grey | `#606060` |
| Font | Open Sans (Arial fallback); Microsoft JhengHei for Traditional Chinese |
| Footer | `{year} © Ubee Interactive, Inc. Proprietary and Confidential. All rights reserved.` |

Full rules: [`skills/ubee-design/references/design-guide.md`](skills/ubee-design/references/design-guide.md).

## Updating the kit

1. Change files in `skills/ubee-design/` only. Every tool reads that one folder.
2. Rebuild and check the examples: `python3 examples/build_sample_deck.py`, `npm install && npm run example:js`.
3. Rebuild the downloads: `sh build-dist.sh`.
4. Bump `version` in `.claude-plugin/plugin.json` and `gemini-extension.json` so installed copies update.

Questions or changes: Rick, Product Line Management.
