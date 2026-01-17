<!--
TEMPLATE: Auto-Loading Component CLAUDE.md
LOCATION: /sdk/src/[component]/CLAUDE.md or any deeply nested directory
PURPOSE: Auto-load context when Claude works in this directory

WHY THIS PATTERN:
- Claude automatically loads CLAUDE.md when entering a directory
- Provides immediate context without explicit loading
- Perfect for SDK directories, component libraries, core modules
- Minimal size since it loads automatically (token efficiency)

KEY DIFFERENCE FROM OTHER PATTERNS:
- Uses "Auto-loaded" header instead of "Read When"
- Optimized for minimal tokens (always loaded)
- Quick reference format over comprehensive docs
- Links out to detailed documentation

TOKEN TARGET: <400 lines (this template is ~170 lines)
-->

> **Auto-loaded**: When working in `[path/to/component]/` directory
> **Last Updated**: [YYYY-MM-DD]

<!-- [CUSTOMIZE THIS] Replace with your component name -->
# [Component Name]

<!-- [CUSTOMIZE THIS] One sentence description -->
This file auto-loads when Claude is working in the [component] directory.

## Component Overview
<!--
WHY THIS TABLE:
- Quick orientation when entering directory
- File -> Purpose mapping at a glance
- Key exports help developers know what's available

[CUSTOMIZE THIS] List all files in this directory.
-->

| File | Purpose | Key Exports |
|------|---------|-------------|
| `[file1].ts` | [Purpose] | `[Export1]`, `[Export2]` |
| `[file2].ts` | [Purpose] | `[Export1]` |
| `[file3].ts` | [Purpose] | `[Export1]`, `[Export2]` |
| `index.ts` | Public exports | Re-exports from above |
| `types.ts` | Type definitions | `[TypeA]`, `[TypeB]` |

## Quick Patterns
<!--
WHY THIS SECTION:
- Most common operations for quick copy-paste
- Reduces need to read full documentation
- Should cover 80% of use cases

[CUSTOMIZE THIS] Add your most common patterns.
-->

### [Pattern 1: Most Common Operation]
```[language]
import { [Export] } from './[file]';

// [Description of what this does]
const result = [Export]({
  [option]: [value],
});
```

### [Pattern 2: Second Most Common]
```[language]
import { [Export] } from './[file]';

// [Description]
```

### [Pattern 3: Third Most Common]
```[language]
// [Description]
```

## Key Invariants
<!--
WHY THIS SECTION:
- Rules that must ALWAYS be followed
- Prevents common mistakes
- Critical for correctness

[CUSTOMIZE THIS] Add your component's rules.
-->

- [Invariant 1]: [Why this matters]
- [Invariant 2]: [Why this matters]
- [Invariant 3]: [Why this matters]

**Never:**
- [Anti-pattern 1]
- [Anti-pattern 2]

## Directory Structure
<!--
OPTIONAL: If directory has significant structure.
[CUSTOMIZE THIS] Show your actual structure.
-->

```
[component]/
├── index.ts           # Public API
├── [core-file].ts     # Core implementation
├── [types].ts         # Type definitions
├── [utils].ts         # Helper functions
└── __tests__/         # Tests for this component
    └── [file].test.ts
```

## Dependencies
<!--
[CUSTOMIZE THIS] What this component depends on.
-->

### Internal
- `@[project]/[package]` - [Why needed]
- `../[sibling]/` - [Relationship]

### External
- `[npm-package]` - [Why needed]

## Local Development
<!--
OPTIONAL: If there are specific dev patterns for this component.
[CUSTOMIZE THIS] Add development-specific info.
-->

### Running Tests
```bash
# Test this component
[your test command]
```

### Common Development Tasks
- [Task 1]: [How to do it]
- [Task 2]: [How to do it]

## Cross-References
<!--
WHY THIS SECTION:
- Links to related components
- Links to parent documentation
- Links to skills for deeper knowledge

[CUSTOMIZE THIS] Link to related resources.
-->

### Sibling Components
- See: @../[sibling-1]/CLAUDE.md - [Relationship]
- See: @../[sibling-2]/CLAUDE.md - [Relationship]

### Parent Documentation
- See: @../../CLAUDE.md - [Parent module] overview

### Skills
- See: @../../../.claude/skills/[skill]/SKILL.md - [Patterns] (+[X]K tokens)

---

<!--
TEMPLATE NOTES:

WHY AUTO-LOADING IS DIFFERENT:
1. Always loaded = must be minimal (token efficient)
2. Quick reference > comprehensive docs
3. Copy-paste patterns > explanations
4. Links to details > inline details

WHAT TO INCLUDE:
- File overview table (essential)
- 2-3 most common patterns (copy-paste ready)
- Key invariants (prevent mistakes)
- Cross-references (navigation)

WHAT NOT TO INCLUDE:
- Detailed implementation explanations (link to docs)
- Complete API reference (link to API doc)
- Historical context (link to detailed docs)
- Rarely-used patterns (link to references)

CUSTOMIZATION CHECKLIST:
- [ ] Updated component name and path
- [ ] Filled in file overview table
- [ ] Added 2-3 common patterns
- [ ] Listed key invariants
- [ ] Added cross-references
- [ ] Kept under 400 lines total
- [ ] Removed template comments
-->
