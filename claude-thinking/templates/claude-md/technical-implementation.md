<!--
TEMPLATE: Technical Implementation CLAUDE.md
LOCATION: /src/[feature]/CLAUDE.md or /features/[feature]/CLAUDE.md
PURPOSE: Document implementation details for a specific feature

WHY THIS PATTERN:
- Feature developers need to understand HOW things work
- Links to skills for operational/reusable knowledge
- Documents architecture decisions and constraints
- Captures known issues and lessons learned

KEY PRINCIPLE:
"For operational knowledge, use skill: @.claude/skills/[skill]/"
- This file: Implementation specifics for THIS feature
- Skills: Reusable patterns across projects
- Don't duplicate - link instead

TOKEN TARGET: <600 lines (this template is ~220 lines)
-->

> **Read When**: Working on [feature-name] features or debugging [feature-name] issues
> **Last Updated**: [YYYY-MM-DD]

<!-- [CUSTOMIZE THIS] Replace with your feature name -->
# [Feature Name] Module

**For operational knowledge, use skill:** @.claude/skills/[relevant-skill]/

<!-- [CUSTOMIZE THIS] Brief description -->
[2-3 sentences explaining what this feature does and its role in the system.]

## Architecture
<!--
WHY THIS SECTION:
- Visual overview helps developers orient quickly
- ASCII diagrams are portable and version-controllable
- Shows component relationships at a glance

[CUSTOMIZE THIS] Replace with your actual architecture.
-->

```
[Component A]
     |
     v
[Component B] --> [Component C]
     |                  |
     v                  v
[Component D]     [External Service]
```

**Key Design Decisions:**
- [Decision 1]: [Brief rationale]
- [Decision 2]: [Brief rationale]

## Key Files
<!--
WHY THIS SECTION:
- Developers need to know WHERE to look
- Organized by purpose, not alphabetically
- Brief description of each file's responsibility

[CUSTOMIZE THIS] List your actual files.
-->

| File | Purpose |
|------|---------|
| `[path/to/main.ts]` | [Main entry point / orchestration] |
| `[path/to/service.ts]` | [Business logic] |
| `[path/to/types.ts]` | [Type definitions] |
| `[path/to/utils.ts]` | [Helper functions] |
| `[path/to/config.ts]` | [Configuration] |

### File Responsibilities

**`[main-file].ts`** - [Detailed responsibility]
- [Specific function 1]
- [Specific function 2]

**`[service-file].ts`** - [Detailed responsibility]
- [Specific function 1]
- [Specific function 2]

## Implementation Details
<!--
WHY THIS SECTION:
- The "how it actually works" explanation
- Helps developers understand before modifying
- Documents non-obvious behavior

[CUSTOMIZE THIS] Explain your implementation.
-->

### [Subsystem/Flow 1]
[Explanation of how this part works]

1. [Step 1]
2. [Step 2]
3. [Step 3]

### [Subsystem/Flow 2]
[Explanation of how this part works]

**Important:** [Critical note about this implementation]

## Configuration
<!--
[CUSTOMIZE THIS] If this feature has configuration.
-->

Configuration in `[config-file-path]`:

| Setting | Type | Default | Description |
|---------|------|---------|-------------|
| `[setting1]` | `[Type]` | `[default]` | [Description] |
| `[setting2]` | `[Type]` | `[default]` | [Description] |

Environment variables:
- `[ENV_VAR_1]` - [Description]
- `[ENV_VAR_2]` - [Description]

## Constraints
<!--
WHY THIS SECTION:
- Explicit rules prevent accidental violations
- Security constraints are critical
- Performance limits documented

[CUSTOMIZE THIS] List your feature's constraints.
-->

### Security
- [Security constraint 1]
- [Security constraint 2]
- Never [security anti-pattern]

### Performance
- [Performance constraint/limit]
- [Scaling consideration]

### Business Rules
- [Business rule 1]
- [Business rule 2]

## Known Issues
<!--
WHY THIS SECTION:
- Prevents developers from hitting known problems
- Documents workarounds
- Tracks what's been fixed (for historical context)

[CUSTOMIZE THIS] Document real issues.
-->

### Active Issues
- **[BUG-XXX]** [Issue description]
  - **Workaround:** [How to work around it]
  - **Status:** [Investigating/In Progress/Waiting]

### Resolved Issues
<!-- Keep for historical context - helps understand WHY certain code exists -->
- **[Fixed YYYY-MM-DD]** [What was wrong and how it was fixed]

## Lessons Learned
<!--
WHY THIS SECTION:
- Captures tribal knowledge
- Prevents repeating mistakes
- Documents "why we do it this way"

[CUSTOMIZE THIS] Add real lessons from development.
-->

- **Decision**: [What was decided]
  - **Rationale**: [Why this approach was chosen]
  - **Trade-offs**: [What was sacrificed]
  - **Outcome**: [How it worked out]

- **Gotcha**: [Non-obvious behavior]
  - **Why**: [Root cause]
  - **Solution**: [How to handle it]

## Testing
<!--
[CUSTOMIZE THIS] Document testing approach.
-->

- **Test location**: `tests/[feature]/`
- **Coverage**: [X]%

### Key Test Scenarios
- [Scenario 1] - `[test-file.test.ts]`
- [Scenario 2] - `[test-file.test.ts]`
- [Edge case 1] - `[test-file.test.ts]`

### Running Tests
```bash
# Run all [feature] tests
[your test command]

# Run specific test
[your specific test command]
```

## Dependencies
<!--
[CUSTOMIZE THIS] Document internal and external dependencies.
-->

### Internal
- `@[project]/[package]` - [Why needed]
- `src/[other-feature]/` - [Integration point]

### External
- `[npm-package]` - [Why needed]

## Cross-References
<!--
WHY THIS SECTION:
- Creates navigable knowledge graph
- Always includes token costs
- Uses @filename syntax

[CUSTOMIZE THIS] Link to related documentation.
-->

### Related Features
- See: @../[related-feature]/CLAUDE.md - [Description]
- See: @../[another-feature]/CLAUDE.md - [Description]

### Skills
- See: @../../.claude/skills/[skill]/SKILL.md - [Operational patterns] (+[X]K tokens)

### Deep Documentation
- See: @[./DETAILED-DOCS.md] - [Complete reference] (+[X]K tokens)

## Maintenance
<!--
[CUSTOMIZE THIS] Document maintenance expectations.
-->

- **Update when**: [Triggers for updating this doc]
- **Owner**: [Team or person]
- **Last reviewed**: [YYYY-MM-DD]

---

<!--
TEMPLATE CUSTOMIZATION CHECKLIST:
- [ ] Updated feature name and description
- [ ] Created architecture diagram
- [ ] Listed all key files with purposes
- [ ] Documented implementation details
- [ ] Added constraints (security, performance, business)
- [ ] Captured known issues
- [ ] Added lessons learned
- [ ] Documented testing approach
- [ ] Created cross-references
- [ ] Removed template comments
-->
