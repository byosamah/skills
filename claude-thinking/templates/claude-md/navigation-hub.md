<!--
TEMPLATE: Navigation Hub CLAUDE.md
LOCATION: Project root /CLAUDE.md
PURPOSE: Route developers to the right documentation quickly

WHY THIS PATTERN:
- Claude reads this first when entering a project
- Task-based routing reduces context loading
- Token costs help developers make informed decisions
- Cross-references create a navigable knowledge graph

USAGE:
1. Copy this file to your project root as CLAUDE.md
2. Replace all [CUSTOMIZE THIS] sections
3. Update navigation table for your project structure
4. Add your tech stack and current focus

TOKEN TARGET: <500 lines (this template is ~200 lines)
-->

> **Read When**: Starting any work on this project or need to find documentation
> **Last Updated**: [YYYY-MM-DD]

<!-- [CUSTOMIZE THIS] Replace with your project name and description -->
# Project: [Project Name]

[One sentence: What does this project do and who is it for?]

## Navigation Index
<!--
WHY THIS TABLE:
- Task-based routing (what you want to DO)
- Shows where to read first, then second
- Token costs help decide whether to follow links
- "(stay here)" means this file has what you need

[CUSTOMIZE THIS] Add rows for your project's common tasks.
-->

| Your Task | Read First | Then Read | Token Cost |
|-----------|-----------|-----------|------------|
| Quick bug fix | (stay here) | - | 0 |
| [Common task 1] | @[path]/CLAUDE.md | - | +[X]K |
| [Common task 2] | @[path]/CLAUDE.md | @[skill]/ | +[X]K |
| [Feature work] | @src/[feature]/CLAUDE.md | @.claude/skills/[skill]/ | +[X]K |
| Database changes | @src/db/CLAUDE.md | [SCHEMA].md | +[X]K |
| SDK development | @sdk/src/core/CLAUDE.md | (auto-loads) | +[X]K |
| Understanding architecture | @docs/architecture/CLAUDE.md | - | +[X]K |

## Tech Stack
<!--
[CUSTOMIZE THIS] List your actual technologies.
Keep it scannable - bullets work best.
-->
- **Backend**: [Language] + [Framework]
- **Database**: [Database] + [ORM if any]
- **Frontend**: [Framework] + [Key libraries]
- **Infrastructure**: [Cloud/hosting]
- **Key dependencies**: [Critical packages]

## Current Focus
<!--
WHY THIS SECTION:
- Tells Claude what you're actively working on
- Helps prioritize relevant context
- Should be updated regularly (weekly minimum)

[CUSTOMIZE THIS] What are you working on right now?
-->
- [Current feature or epic]
- [Secondary focus]
- [Technical debt being addressed]

## Key Directories
<!--
[CUSTOMIZE THIS] Your project's important directories.
Helps Claude orient quickly.
-->
- `src/` - Main application source
- `packages/` - Published packages (if monorepo)
- `sdk/` - SDK implementations
- `tests/` - Test files
- `.claude/` - Claude Code configuration
  - `skills/` - Reusable knowledge
  - `agents/` - Task-specific agents
  - `commands/` - Custom slash commands

## Cross-References
<!--
WHY THIS SECTION:
- Creates navigable links to related documentation
- Uses @filename syntax for consistency
- Always includes token costs

[CUSTOMIZE THIS] Link to your skills and key CLAUDE.md files.
-->

### Skills
- See: @.claude/skills/[skill-1]/SKILL.md - [description] (+[X]K tokens)
- See: @.claude/skills/[skill-2]/SKILL.md - [description] (+[X]K tokens)

### Feature Documentation
- See: @src/[feature-1]/CLAUDE.md - [description] (+[X]K tokens)
- See: @src/[feature-2]/CLAUDE.md - [description] (+[X]K tokens)

### Architecture
- See: @docs/architecture/CLAUDE.md - System design (+[X]K tokens)
- See: @docs/database/SCHEMA.md - Database schema (+[X]K tokens)

## Quick Commands
<!--
[CUSTOMIZE THIS] If you have custom commands, list them here.
-->
- `/today` - Start daily work session
- `/review [file]` - Code review workflow
- `/[custom]` - [description]

## User Preferences
<!--
WHY THIS SECTION:
- Tells Claude HOW you want to work
- Persists across sessions
- Can be overridden in conversation

[CUSTOMIZE THIS] Add your working style preferences.
-->

### Learning Mode
LEARNING MODE: I want to understand, not just receive code.
- Explain WHY before HOW
- Show me alternatives before choosing
- Use ASCII diagrams for architecture
- Warn me about risks before proceeding

### Risk Warnings
RISK WARNINGS: Always warn me before:
- Destructive operations (deleting data, dropping tables)
- Expensive operations (cloud resources, API costs)
- Security-sensitive changes (auth, permissions)
- Hard-to-reverse decisions

### Code Style
<!--
[CUSTOMIZE THIS] Add project-specific code preferences.
-->
- [Prefer X pattern over Y]
- [Always use Z for error handling]
- [Follow conventions in /docs/STYLE_GUIDE.md]

## Quick Reference
<!--
OPTIONAL: Add frequently needed snippets or commands.
[CUSTOMIZE THIS] Add project-specific quick references.
-->

### Development Commands
```bash
# Start development server
[your command here]

# Run tests
[your command here]

# Build for production
[your command here]
```

### Environment Setup
- Required: [Node version, Python version, etc.]
- Config: Copy `.env.example` to `.env`
- Database: [Setup instructions]

---

<!--
TEMPLATE CUSTOMIZATION CHECKLIST:
- [ ] Updated project name and description
- [ ] Filled in navigation table with real paths
- [ ] Listed actual tech stack
- [ ] Set current focus area
- [ ] Added key directories
- [ ] Created cross-references with real skills
- [ ] Added user preferences
- [ ] Removed these template comments
-->
