# Directory Structure Guide

> **Read When**: Setting up a new project structure or adding CLAUDE.md files to an existing project.
> **Last Updated**: 2025-12-30

How to organize your `.claude/` directory and CLAUDE.md files for maximum effectiveness with Claude Code.

## The Core Structure

```
project-root/
├── CLAUDE.md                  # Root navigation hub (always read first)
├── .claude/
│   ├── skills/                # Reusable domain knowledge
│   │   ├── SKILL.md           # Skill entry points
│   │   └── references/        # Deep-dive documentation
│   ├── agents/                # Task-specific subagents
│   │   └── [agent-name].md    # Agent definitions
│   └── commands/              # Custom slash commands
│       └── [command-name].md  # Command definitions
├── src/                       # Your source code
│   ├── [feature]/
│   │   └── CLAUDE.md          # Feature-specific context
│   └── core/
│       └── CLAUDE.md          # Auto-loaded when in core/
├── packages/
│   └── [package]/
│       └── CLAUDE.md          # API reference for package
└── docs/
    └── CLAUDE.md              # Documentation context
```

## File Purposes

### CLAUDE.md Purpose Types

Every CLAUDE.md file should serve ONE of these purposes:

| Purpose | Location | Contains | Token Target |
|---------|----------|----------|--------------|
| **Navigation Hub** | Root `/CLAUDE.md` | Task routing table, links to everything | <500 lines |
| **API Reference** | Package level | API docs only, "This file contains API reference" | <800 lines |
| **Technical Implementation** | Feature level | Implementation details, "For operational knowledge, use skill" | <600 lines |
| **Component Docs** | SDK/src level | Auto-loads when working in directory | <400 lines |

### CLAUDE.md Header Pattern (REQUIRED)

Every CLAUDE.md file MUST start with this header:

```markdown
> **Read When**: [specific scenario that triggers reading this file]
> **Last Updated**: [YYYY-MM-DD]
```

**Examples:**
```markdown
> **Read When**: Starting any work on this project or need to find documentation
> **Last Updated**: 2025-12-30

> **Read When**: Working with the authentication API or debugging auth issues
> **Last Updated**: 2025-12-28

> **Read When**: Modifying core SDK components or understanding agent lifecycle
> **Last Updated**: 2025-12-25
```

### CLAUDE.md (Root Level) - Navigation Hub

The primary context file. Claude reads this first when entering a project.

**Purpose**: Route developers to the right documentation quickly.

**Must Include:**
- Navigation index table (task-based routing)
- Token cost awareness for linked files
- Cross-references using `@filename` syntax
- Project purpose and tech stack summary

**Example Navigation Hub:**
```markdown
> **Read When**: Starting any work on this project or need to find documentation
> **Last Updated**: 2025-12-30

# Project: TaskFlow

## Purpose
A task management API for teams with real-time collaboration.

## Navigation Index

| Your Task | Read First | Then Read | Token Cost |
|-----------|-----------|-----------|------------|
| Adding a feature | @src/features/CLAUDE.md | @.claude/skills/api-design/ | +2K |
| Database changes | @src/db/CLAUDE.md | DATABASE.md | +8K |
| Authentication work | @src/auth/CLAUDE.md | @.claude/skills/auth-patterns/ | +3K |
| SDK development | @sdk/src/core/CLAUDE.md | (auto-loads) | +1K |

## Tech Stack
- Backend: Node.js + Express + TypeScript
- Database: PostgreSQL + Prisma ORM

## Cross-References
- See: @.claude/skills/api-design/SKILL.md - REST conventions
- See: @.claude/skills/auth-patterns/SKILL.md - JWT patterns
- See: @docs/architecture/CLAUDE.md - System design (+5K tokens)

## User Preferences
LEARNING MODE: Explain decisions before implementing.
```

### Auto-Loading Component CLAUDE.md

For SDK or core directories, create CLAUDE.md files that auto-load when working in that directory.

**Example:** `sdk/src/core/CLAUDE.md`
```markdown
> **Auto-loaded**: When working in `sdk/src/core/` directory
> **Last Updated**: 2025-12-30

# Core SDK Components

This file auto-loads when Claude is working in the core directory.

## Component Overview
- `agent.ts` - Agent lifecycle management
- `context.ts` - Context system
- `tools.ts` - Tool registration

## Key Patterns
[Implementation patterns specific to this directory]

## Cross-References
- See: @../context/CLAUDE.md - Context system details
- See: @../../CLAUDE.md - SDK overview
```

### Package-Level CLAUDE.md - API Reference

For packages, create API-focused CLAUDE.md files.

**Example:** `packages/api-client/CLAUDE.md`
```markdown
> **Read When**: Using or modifying the API client package
> **Last Updated**: 2025-12-30

# API Client Package

**This file contains API reference only.** For implementation patterns, see @.claude/skills/api-client/.

## Public API
- `createClient(config)` - Initialize client
- `client.get(path)` - GET request
- `client.post(path, data)` - POST request

## Configuration
[API configuration options]

**For complete schema**: See DATABASE.md (+8K tokens)
```

### Feature-Level CLAUDE.md - Technical Implementation

For features, create implementation-focused CLAUDE.md files.

**Example:** `src/auth/CLAUDE.md`
```markdown
> **Read When**: Working on authentication features or debugging auth issues
> **Last Updated**: 2025-12-30

# Authentication Module

**For operational knowledge, use skill:** @.claude/skills/auth-patterns/

## Architecture
Uses JWT with refresh token rotation.

## Key Files
- `middleware/auth.ts` - JWT verification
- `services/token.ts` - Token generation/rotation
- `routes/auth.ts` - Login/logout/refresh endpoints

## Security Constraints
- Never log tokens or passwords
- Refresh tokens must be single-use
- Rate limit login attempts (5/minute/IP)

## Cross-References
- See: @../users/CLAUDE.md - User management
- See: @../../.claude/skills/security/ - Security patterns (+4K tokens)
```

## Cross-Reference Syntax

Use `@filename` syntax to create clear, searchable links between documents:

### Basic Syntax
```markdown
See: @path/to/file.md - Brief description
See: @../relative/path/CLAUDE.md - Description
See: @.claude/skills/topic/SKILL.md - Skill reference
```

### Examples
```markdown
## Cross-References
- See: @Agent-Builder/CLAUDE.md - Overview of agent building
- See: @../context/CLAUDE.md - Context system details
- See: @sdk/src/core/CLAUDE.md - Core SDK components
- See: @.claude/skills/api-design/SKILL.md - REST API conventions

## Related Files
- @src/auth/middleware.ts - JWT verification implementation
- @config/auth.yml - Authentication configuration
- @tests/auth.test.ts - Authentication test suite
```

### When to Use @-References
- **Always** when linking to other CLAUDE.md files
- **Always** when linking to skills
- **Always** when pointing to specific code files
- **Always** in navigation tables

## Token Cost Awareness

Always indicate token costs for linked documentation to help developers make informed decisions:

### In Navigation Tables
```markdown
| Your Task | Read First | Then Read | Token Cost |
|-----------|-----------|-----------|------------|
| Quick fix | (stay here) | - | 0 |
| Database work | @src/db/CLAUDE.md | DATABASE.md | +8K |
| Deep dive | @references/COMPLETE.md | - | +10K |
```

### In Cross-References
```markdown
## Cross-References
- See: @.claude/skills/auth/ - Authentication (+3K tokens)
- See: @docs/architecture/CLAUDE.md - System design (+5K tokens)
- **For complete schema**: See DATABASE.md (+8K tokens)
```

### Token Estimation Guidelines
| Content Type | Typical Range | Notes |
|--------------|---------------|-------|
| CLAUDE.md (simple) | 500-1K tokens | Basic context |
| CLAUDE.md (detailed) | 1-3K tokens | With examples |
| SKILL.md | 2-4K tokens | Should stay under 500 lines |
| Reference file | 5-15K tokens | Deep documentation |
| Complete API docs | 10-30K tokens | Full reference |

---

## skills/ Directory

Contains reusable knowledge that applies across projects or sessions.

**Structure:**
```
skills/
├── [topic]/
│   ├── SKILL.md           # Main entry (<500 lines)
│   ├── [DETAIL].md        # Root-level details
│   └── references/        # Deep documentation
│       └── [topic].md
```

**When to create a skill:**
- Knowledge is reusable across projects
- Topic has substantial depth (>500 lines potential)
- Others would benefit from this documentation

### agents/ Directory

Contains definitions for task-specific subagents.

**Structure:**
```
agents/
├── code-reviewer.md       # Code review specialist
├── test-writer.md         # Test generation agent
├── api-designer.md        # API design consultant
└── doc-writer.md          # Documentation specialist
```

**Agent Definition Format:**
```markdown
# [Agent Name]

## Role
[One sentence describing the agent's specialty]

## Responsibilities
- [Specific task 1]
- [Specific task 2]

## Skills to Use
- Reference: `skills/[relevant-skill]/`

## Constraints
- [Limitations or boundaries]

## Output Format
[How the agent should format responses]
```

### commands/ Directory

Contains custom slash commands for repetitive workflows.

**Structure:**
```
commands/
├── review.md              # /review command
├── test.md                # /test command
└── deploy-check.md        # /deploy-check command
```

**Command Format:**
```markdown
# /[command-name]

## Purpose
[What this command does]

## Usage
/[command-name] [arguments]

## Steps
1. [Step 1]
2. [Step 2]

## Output
[Expected output format]
```

## Hierarchical CLAUDE.md Structure

A mature project should have CLAUDE.md files at multiple levels, each serving a distinct purpose:

```
/CLAUDE.md                                    # Navigation hub (root)
/features/[feature]/CLAUDE.md                 # Feature overview
/features/[feature]/components/[name]/CLAUDE.md  # Deep dive (auto-loaded)
/packages/[package]/CLAUDE.md                 # API reference
/sdk/src/[component]/CLAUDE.md                # Auto-loaded component docs
```

### Purpose by Level

| Level | Purpose | Token Target | Example |
|-------|---------|--------------|---------|
| Root | Navigation hub, task routing | <500 lines | `/CLAUDE.md` |
| Feature | Feature overview, key files | <400 lines | `/features/auth/CLAUDE.md` |
| Component | Auto-loaded when working here | <300 lines | `/sdk/src/core/CLAUDE.md` |
| Package | API reference only | <500 lines | `/packages/api/CLAUDE.md` |
| Deep dive | Reference for edge cases | No limit | `/references/COMPLETE.md` |

## Hierarchy and Precedence

Claude reads context in this order (later overrides earlier):

1. **Global settings** (~/.claude/CLAUDE.md)
2. **Project root** (CLAUDE.md)
3. **Directory-specific** (src/[module]/CLAUDE.md) - auto-loads when working in directory
4. **Skills** (loaded on-demand)
5. **Conversation** (in-session instructions)

**Implication:** Put general rules at project root, specific overrides in subdirectories.

## Directory Maturity Levels

### Level 1: Getting Started
```
.claude/
└── CLAUDE.md              # Just project basics
```

### Level 2: Growing Project
```
.claude/
├── CLAUDE.md              # Expanded context
├── skills/
│   └── [domain].md        # First domain skill
└── commands/
    └── review.md          # First custom command
```

### Level 3: Mature Project
```
.claude/
├── CLAUDE.md              # Comprehensive context
├── skills/
│   ├── [domain-1]/        # Multiple skills
│   │   ├── SKILL.md
│   │   └── references/
│   └── [domain-2]/
├── agents/
│   ├── reviewer.md        # Specialized agents
│   └── tester.md
└── commands/
    ├── review.md          # Multiple commands
    ├── test.md
    └── deploy.md
```

## Best Practices

**1. Start Minimal**
Don't pre-create structure. Let it grow organically from actual needs.

**2. Single Source of Truth**
Each piece of knowledge lives in one place. Link, don't duplicate.

**3. Keep CLAUDE.md Files Focused**
- Root: Project-wide context
- Subdirectory: Module-specific context
- Skill: Reusable knowledge

**4. Use Consistent Naming**
- Skills: `noun-noun` (e.g., `api-design`, `auth-patterns`)
- Agents: `role-name` (e.g., `code-reviewer`, `test-writer`)
- Commands: `verb` (e.g., `review`, `test`, `deploy`)

**5. Link Generously**
Cross-reference between files. Help Claude (and humans) navigate.

## Common Mistakes

**Too Many CLAUDE.md Files**
- Problem: Every folder has one, causing confusion
- Solution: Only create when genuinely needed

**Skills in Wrong Location**
- Problem: Skills mixed with project code
- Solution: All skills in `.claude/skills/`

**Duplicate Information**
- Problem: Same info in CLAUDE.md and a skill
- Solution: Put in one place, link from the other

**Overly Deep Nesting**
- Problem: `skills/domain/subdomain/subsubdomain/...`
- Solution: Keep skills flat, use references/ for depth

## Migration Guide

**From No Structure:**
1. Create `.claude/CLAUDE.md` with project basics
2. Work normally for a week
3. Notice repeated explanations -> create first skill
4. Notice complex modules -> add subdirectory CLAUDE.md

**From Flat Structure:**
1. Identify reusable vs project-specific content
2. Move reusable -> skills/
3. Keep project-specific in CLAUDE.md
4. Add cross-references
