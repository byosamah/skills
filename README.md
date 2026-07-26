# Claude Code Skills Collection

A collection of custom skills for [Claude Code](https://claude.ai/claude-code) that extend its capabilities with specialized knowledge, workflows, and tool integrations.

## What Are Skills?

Skills are modular, self-contained packages that transform Claude from a general-purpose agent into a specialized agent equipped with procedural knowledge. Think of them as "onboarding guides" for specific domains or tasks.

## Installation

Copy skills to your Claude Code skills directory:

```bash
# Clone the repo
git clone https://github.com/byosamah/skills.git

# Copy to Claude Code skills directory
cp -r skills/* ~/.claude/skills/
```

## Skills Overview

### Document Processing

| Skill | Description |
|-------|-------------|
| **[pdf](./pdf)** | Comprehensive PDF manipulation toolkit for extracting text/tables, creating PDFs, merging/splitting documents, and handling forms |
| **[docx](./docx)** | Word document creation, editing, and analysis with tracked changes, comments, and formatting preservation |
| **[pptx](./pptx)** | PowerPoint creation, editing, and analysis with layouts, speaker notes, and comments |
| **[xlsx](./xlsx)** | Spreadsheet manipulation with formulas, formatting, data analysis, and visualization |

### AI Content Generation

| Skill | Description |
|-------|-------------|
| **[nano-banana](./nano-banana)** | Generate AND edit images using Gemini 3.1 Flash Image (Nano Banana 2) - create visuals, transform photos, apply style transfers |
| **[sora-2](./sora-2)** | Generate professional videos using OpenAI's Sora 2 API with intelligent prompt enhancement |
| **[veo-video-generator](./veo-video-generator)** | Generate videos using Google VEO 3.1 (Standard or Fast) for animations, explainers, motion graphics |
| **[headshot-style-transfer](./headshot-style-transfer)** | Apply portrait style from a reference image while preserving exact face and features |

### Web Development

| Skill | Description |
|-------|-------------|
| **[frontend-design](./frontend-design)** | Create distinctive, production-grade frontend interfaces that avoid generic AI aesthetics |
| **[cloning](./cloning)** | Clone any website's design system (90-95% fidelity) using Gemini 3 - captures CSS, animations, design tokens |
| **[cloningv2](./cloningv2)** | Enhanced website cloning (98-100% fidelity) with 7 extraction layers including framework detection |
| **[react-best-practices](./react-best-practices)** | React and Next.js performance optimization guidelines from Vercel Engineering (40+ rules) |
| **[lemon-squeezy](./lemon-squeezy)** | Implement Lemon Squeezy payments, subscriptions, webhooks, and license keys |
| **[webapp-testing](./webapp-testing)** | Test web applications using agent-browser CLI - verify UI, debug behavior, capture screenshots |

### Planning & Strategy

| Skill | Description |
|-------|-------------|
| **[spec-creator](./spec-creator)** | Create comprehensive SPEC.md files for project ideas through intelligent interviewing |
| **[course-builder](./course-builder)** | Design and launch online courses, live cohorts, and workshops with curriculum planning |
| **[claude-thinking](./claude-thinking)** | Methodology for collaborating effectively with Claude Code using structured documentation |

### Developer Tools

| Skill | Description |
|-------|-------------|
| **[mcp-builder](./mcp-builder)** | Guide for creating high-quality MCP (Model Context Protocol) servers in Python or TypeScript |
| **[skill-creator](./skill-creator)** | Guide for creating effective skills that extend Claude's capabilities |
| **[reflect](./reflect)** | Self-improving skill system - analyze conversations and update skills with learnings |

### Shared Utilities

| Directory | Description |
|-----------|-------------|
| **[_shared](./_shared)** | Shared Python utilities used across multiple skills (API key management, etc.) |

### Binary Skills

| File | Description |
|------|-------------|
| **marc-lou-mindset.skill** | Binary skill file |
| **sora-2/sora-2.skill** | Binary skill file for Sora 2 video generation |

## Usage

Invoke skills in Claude Code with the slash command format:

```
/pdf - Work with PDF documents
/docx - Work with Word documents
/cloning https://example.com - Clone a website
/spec-creator - Create a project specification
/frontend-design - Build distinctive UI
```

## Requirements

Some skills require API keys:

- **Gemini-powered skills** (nano-banana-pro, cloning, cloningv2, veo, headshot-style-transfer): Set `GEMINI_API_KEY`
- **Sora 2**: Set `OPENAI_API_KEY` with Sora access
- **Lemon Squeezy**: Set up Lemon Squeezy account and API credentials

## License

Individual skills may have different licenses. Check each skill's `LICENSE.txt` or SKILL.md frontmatter for details.

---

Made with Claude Code
