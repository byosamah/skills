---
name: claude-thinking
description: Comprehensive methodology for collaborating effectively with Claude Code using structured documentation, skill-based architecture, and incremental development principles. Use when setting up new projects with Claude Code, creating documentation strategies, designing skill architectures, establishing development workflows, organizing .claude/ directories, deciding when to create skills vs CLAUDE.md content, building feature-specific subagents, or adopting research-first development practices. Triggers on requests like "help me set up Claude Code for my project," "how should I organize my documentation," "when should I create a skill," "how do I work effectively with Claude Code," "teach me your Claude Code workflow," or "use the claude-thinking methodology."
context: fork
---

# Claude Thinking Methodology

**For product designers and developers** who want to collaborate effectively with Claude Code through philosophy-first practices and structured documentation.

**Token estimate:** ~2,500 tokens | **Handles:** 80% of daily Claude Code collaboration tasks

---

## Why This Methodology Exists

Most people use Claude Code as a code generator. They ask for features, get code, paste it, and hope it works. This creates:
- Code you do not understand
- Decisions you cannot explain
- Context that evaporates between sessions
- Rework when requirements shift

**This methodology inverts that model.** Claude becomes a learning partner who helps you understand what you are building, why you are building it, and how to maintain it.

**The Core Insight:** The time you invest in documentation and understanding pays compound interest. Every decision you document, every pattern you capture, every lesson you record - they all reduce friction in future sessions.

---

## Philosophy: The Three Principles

**1. Understanding Over Speed**
Do not optimize for getting code fast. Optimize for understanding what the code does. Speed comes naturally when you understand your system.

**2. Context is Everything**
Claude has no memory between sessions. Your documentation IS Claude's memory. Well-structured context enables remarkable results; poor context leads to frustrating repetition.

**3. Incremental Beats Ambitious**
Small verified steps always outperform large leaps of faith. Each step should be testable, reversible, and understandable on its own.

---

## Decision Tree: Where Do I Start?

| I want to... | Go to... | Tokens |
|--------------|----------|--------|
| Start a new project | [Quick Start](#quick-start-5-minutes) below | 0 |
| Begin today's work session | Run `/today` or see [Daily Workflow](#daily-workflow) | 0 |
| Learn before implementing | [Request Research](#pattern-2-request-research-first) below | 0 |
| Decide: skill vs CLAUDE.md | [The Skill Decision](#the-skill-decision) below | 0 |
| Get a copy-paste template | [Templates](#templates) below | 0 |
| Structure my .claude/ directory | [DIRECTORY-STRUCTURE.md](DIRECTORY-STRUCTURE.md) | +3K |
| Create CLAUDE.md files | [references/claude-md-patterns.md](references/claude-md-patterns.md) | +4K |
| Create a new skill | [SKILL-CREATION-GUIDE.md](SKILL-CREATION-GUIDE.md) | +3K |
| Build a subagent | [AGENT-PATTERNS.md](AGENT-PATTERNS.md) | +2K |
| Understand all principles deeply | [DEVELOPMENT-PRINCIPLES.md](DEVELOPMENT-PRINCIPLES.md) | +3K |
| See complete workflow examples | [references/workflow-examples.md](references/workflow-examples.md) | +8K |
| Browse all preference patterns | [references/user-preferences.md](references/user-preferences.md) | +4K |
| Debug methodology problems | [references/troubleshooting.md](references/troubleshooting.md) | +4K |

## Quick Start (5 minutes)

### New Project Setup

```bash
# Create the structure
mkdir -p .claude/{skills,agents,commands}
touch .claude/CLAUDE.md
```

### Your First CLAUDE.md

Copy this template and customize:

```markdown
> **Read When**: Starting any work on this project or need to find documentation
> **Last Updated**: [today's date]

# [Project Name]

## Purpose
[One sentence: What does this project do?]

## Navigation Index

| Your Task | Read First | Then Read | Token Cost |
|-----------|-----------|-----------|------------|
| [Common task 1] | (stay here) | - | 0 |
| [Common task 2] | @src/feature/CLAUDE.md | - | +1K |

## Tech Stack
- [Language/Framework]
- [Database]
- [Key dependencies]

## Current Focus
[What are you working on right now?]

## Cross-References
- See: @.claude/skills/[skill]/ - [description]
- See: @src/[feature]/CLAUDE.md - [description]

## User Preferences
LEARNING MODE: I want to understand, not just receive code.
- Explain WHY before HOW
- Show me alternatives before choosing
- Use ASCII diagrams for architecture
- Warn me about risks before proceeding
```

### The Growth Rule

Do not pre-create skills or elaborate documentation. Start minimal. Add documentation when you notice:
- Explaining the same thing twice
- Context getting lost between sessions
- A topic that deserves its own reference

---

## Templates

Portable, copy-paste ready templates for immediate use. Each template includes comments explaining WHY each section exists and `[CUSTOMIZE THIS]` markers.

### Agent Templates
| Template | Use For | Path |
|----------|---------|------|
| Skill Documentation Architect | Creating/maintaining skill documents | [templates/agents/skill-documentation-architect.md](templates/agents/skill-documentation-architect.md) |
| Code Reviewer | Systematic code review | [templates/agents/code-reviewer.md](templates/agents/code-reviewer.md) |
| Feature Squad | Feature-specific expert agents | [templates/agents/feature-squad.md](templates/agents/feature-squad.md) |

### Command Templates
| Template | Use For | Path |
|----------|---------|------|
| Today | Daily standup workflow | [templates/commands/today.md](templates/commands/today.md) |
| Review | Code review workflow | [templates/commands/review.md](templates/commands/review.md) |

### CLAUDE.md Templates
| Template | Location | Use For | Path |
|----------|----------|---------|------|
| Navigation Hub | Root `/CLAUDE.md` | Task routing, cross-references | [templates/claude-md/navigation-hub.md](templates/claude-md/navigation-hub.md) |
| API Reference | Package level | API docs only pattern | [templates/claude-md/api-reference.md](templates/claude-md/api-reference.md) |
| Technical Implementation | Feature level | Implementation details | [templates/claude-md/technical-implementation.md](templates/claude-md/technical-implementation.md) |
| Auto-Loading Component | SDK/component level | Auto-loads when in directory | [templates/claude-md/auto-loading-component.md](templates/claude-md/auto-loading-component.md) |

**Usage:** Copy the template to your project, search for `[CUSTOMIZE THIS]`, and replace with your specifics.

---

## Daily Workflow

**Starting your day?** The `/today` command (if configured) or this pattern:

```
Good morning! I am continuing work on [project].
Last session we: [brief summary]
Today I want to: [goal]
Please check .claude/CLAUDE.md for project context.
```

**Ending your day?** Always capture what you learned:

```
Before we stop, please summarize:
1. What we accomplished
2. Decisions made and why
3. What should be documented
4. What is next
```

---

## The Skill Decision

**The simple test:** "Would I want this knowledge in another project?"
- Yes = Create a skill
- No = Keep in CLAUDE.md

**Create a SKILL when:**
- Knowledge is reusable (not tied to one codebase)
- Topic has depth (more than 200 lines of potential content)
- You keep re-explaining the same concepts
- Others would benefit (team members, future you)

**Keep in CLAUDE.md when:**
- Content is project-specific
- Information is simple (under 100 lines)
- Context changes frequently
- It is a preference or constraint for this project only

### CLAUDE.md Purpose Types

Choose the right type for your location:

| Type | Location | Use For |
|------|----------|---------|
| **Navigation Hub** | Root `/CLAUDE.md` | Task routing table, links to everything |
| **API Reference** | Package level | API docs only, use "This file contains API reference" |
| **Technical Implementation** | Feature level | Implementation details, link to skills for operations |
| **Component Docs** | SDK/src directories | Auto-loaded when working in directory |

See [DIRECTORY-STRUCTURE.md](DIRECTORY-STRUCTURE.md) for complete patterns with examples (+2K tokens).

---

## Top 5 Daily Patterns (Copy-Paste Ready)

These are the patterns you will use most often. Copy them directly into your conversations.

### Pattern 1: Activate Learning Mode

Use this when you want to understand, not just receive code:

```
LEARNING MODE for this session:
- Explain WHY before showing me HOW
- Show me 2-3 alternatives before recommending one
- Use ASCII diagrams for anything architectural
- Pause for my confirmation before major changes
- Warn me explicitly about any risks
```

### Pattern 2: Request Research First

Use this before implementing any significant feature:

```
Before we implement [feature], help me understand:
1. What approaches exist for this?
2. What are the trade-offs of each?
3. Given my constraints, which fits best?
4. What gotchas should I know about?
```

**Example:**
```
Before we implement authentication, help me understand:
1. What approaches exist? (sessions, JWT, OAuth, etc.)
2. What are the trade-offs of each?
3. Given that I need stateless auth for scaling, which fits?
4. What security gotchas should I know about?
```

### Pattern 3: Request Incremental Implementation

Use this to break large features into digestible steps:

```
Let's implement [feature] incrementally.
Break it into the smallest possible steps.
After each step, pause for me to verify and confirm.
Do not proceed without my go-ahead.
```

### Pattern 4: Request Architecture Visualization

Use this before implementing complex systems:

```
Before we implement, show me an ASCII diagram of:
- The data flow through the system
- How the components interact
- Where this fits in the existing architecture
```

### Pattern 5: End-of-Session Capture

Use this before ending any work session:

```
Before we stop, summarize:
1. What we accomplished today
2. Key decisions made and WHY
3. Anything that should be added to CLAUDE.md
4. What we should tackle next session
```

---

## Quick Reference: Common Operations

### Create a Skill
```bash
mkdir -p .claude/skills/[topic-name]
touch .claude/skills/[topic-name]/SKILL.md
```
See [SKILL-CREATION-GUIDE.md](SKILL-CREATION-GUIDE.md) for the full template.

### Create a Subagent
```bash
touch .claude/agents/[agent-name].md
```
See [AGENT-PATTERNS.md](AGENT-PATTERNS.md) for agent templates.

### Capture Lessons Learned
After any significant work session:
```
What did we learn that should be documented?
- Any decisions that should be recorded?
- Any gotchas future-me should know?
- Any patterns worth capturing in a skill?
```

### Request Risk Warnings
Add to your CLAUDE.md preferences:
```
RISK WARNINGS: Always warn me before:
- Destructive operations (deleting data, dropping tables)
- Expensive operations (cloud resources, API costs)
- Security-sensitive changes (auth, permissions)
- Hard-to-reverse decisions
```

### Pause for Verification
Mid-implementation checkpoint:
```
Let's pause. Before we continue:
1. Does this match my understanding?
2. Any concerns about this approach?
3. Should we adjust anything?
```

---

## Anti-Patterns to Avoid

| Anti-Pattern | Why It Hurts | Better Approach |
|--------------|--------------|-----------------|
| Documentation Debt | "I'll document later" = never | Document decisions as you make them |
| Context Amnesia | Starting fresh each session | Reference CLAUDE.md at session start |
| Skill Sprawl | A skill for every tiny topic | Skills for substantial, reusable knowledge |
| Over-Specification | 1000 lines of rules upfront | Start minimal, grow organically |
| Skipping Research | Jumping straight to code | Understanding prevents rework |

---

## User Preference Quick Reference

| Mode | Signal to Add | Effect |
|------|---------------|--------|
| Learning | "Explain WHY before HOW" | Slower pace, more understanding |
| Visual | "Use ASCII diagrams" | Architecture visualizations |
| Safe | "Warn me about risks" | Explicit alerts before dangerous ops |
| Incremental | "Small verified steps" | Frequent checkpoints |
| Research-First | "Explore options first" | Trade-off analysis before decisions |

For complete preference patterns and presets, see [references/user-preferences.md](references/user-preferences.md).

---

## Navigation: Where to Go Next

| For... | Read... | Tokens |
|--------|---------|--------|
| Copy-paste templates | [templates/](#templates) (agents, commands, CLAUDE.md) | varies |
| Setting up directory structure | [DIRECTORY-STRUCTURE.md](DIRECTORY-STRUCTURE.md) | +3K |
| CLAUDE.md patterns and examples | [references/claude-md-patterns.md](references/claude-md-patterns.md) | +4K |
| Creating skills properly | [SKILL-CREATION-GUIDE.md](SKILL-CREATION-GUIDE.md) | +3K |
| Deep development principles | [DEVELOPMENT-PRINCIPLES.md](DEVELOPMENT-PRINCIPLES.md) | +3K |
| Building subagents | [AGENT-PATTERNS.md](AGENT-PATTERNS.md) | +2K |
| Complete workflow examples | [references/workflow-examples.md](references/workflow-examples.md) | +8K |
| All user preferences | [references/user-preferences.md](references/user-preferences.md) | +4K |
| Debugging problems | [references/troubleshooting.md](references/troubleshooting.md) | +4K |

---

## Skill Metadata

- **Last updated:** 2025-12-30
- **Review frequency:** Monthly
- **Primary audience:** Product designers and developers learning Claude Code
- **Companion skill:** `skill-documentation-architect` for technical implementation documentation
- **Patterns from:** R/ project real-world usage
