<!--
TEMPLATE: API Reference CLAUDE.md
LOCATION: /packages/[package-name]/CLAUDE.md
PURPOSE: Document public APIs only - minimal context approach

WHY THIS PATTERN:
- Package consumers need API docs, not implementation details
- Keeps package documentation focused and scannable
- Links to skills for HOW to use (operational knowledge)
- Links to detailed references for edge cases

KEY PRINCIPLE:
"This file contains API reference only."
- Don't explain HOW to implement features
- Don't include tutorials or guides
- Don't duplicate information from skills
- DO document what the public API is

TOKEN TARGET: <800 lines (this template is ~180 lines)
-->

> **Read When**: Using or modifying the [package-name] package
> **Last Updated**: [YYYY-MM-DD]

<!-- [CUSTOMIZE THIS] Replace with your package name -->
# [Package Name]

**This file contains API reference only.** For implementation patterns and usage guides, see @.claude/skills/[relevant-skill]/.

<!-- [CUSTOMIZE THIS] One sentence description -->
[What this package does in one sentence.]

## Installation
<!--
[CUSTOMIZE THIS] Your actual installation command.
-->
```bash
npm install @[scope]/[package-name]
# or
yarn add @[scope]/[package-name]
# or
pnpm add @[scope]/[package-name]
```

## Quick Start
<!--
[CUSTOMIZE THIS] Minimal working example.
This should be copy-paste ready.
-->
```[language]
import { [MainExport] } from '@[scope]/[package-name]';

const instance = [MainExport]({
  // minimal required config
});

// Basic usage
const result = await instance.[commonMethod]();
```

## Public API
<!--
WHY THIS STRUCTURE:
- Function signature first (scannable)
- Parameters in table (easy reference)
- Code example (copy-paste ready)
- Return value documented

[CUSTOMIZE THIS] Document each public export.
-->

### [FunctionOrClassName]([params])

[One sentence description of what this does.]

```[language]
const result = [FunctionOrClassName]({
  [param1]: [value1],
  [param2]: [value2],
});
```

**Parameters:**
| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| `[param1]` | `[Type]` | Yes | - | [Description] |
| `[param2]` | `[Type]` | No | `[default]` | [Description] |

**Returns:** `[ReturnType]` - [Description of return value]

**Throws:**
- `[ErrorType]` - [When this error occurs]

---

### [AnotherFunction]([params])

[One sentence description.]

```[language]
// Example usage
```

**Parameters:**
| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|

**Returns:** `[ReturnType]`

---

## Types
<!--
[CUSTOMIZE THIS] Document exported types/interfaces.
-->

### [TypeName]

```[language]
interface [TypeName] {
  [property1]: [Type];  // [Description]
  [property2]: [Type];  // [Description]
}
```

---

## Configuration Options
<!--
[CUSTOMIZE THIS] If your package has configuration.
-->

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `[option1]` | `[Type]` | `[default]` | [Description] |
| `[option2]` | `[Type]` | `[default]` | [Description] |

## Error Handling
<!--
[CUSTOMIZE THIS] Document error types and handling.
-->

All methods throw `[ErrorClass]` on failure:

```[language]
try {
  await [operation]();
} catch (error) {
  if (error instanceof [ErrorClass]) {
    console.log(error.code, error.message);
  }
}
```

**Error Codes:**
| Code | Meaning | Resolution |
|------|---------|------------|
| `[ERROR_CODE]` | [What happened] | [How to fix] |

## Cross-References
<!--
WHY SEPARATE CONCERNS:
- This file: WHAT the API is
- Skills: HOW to use it effectively
- Detailed docs: EVERYTHING about edge cases

[CUSTOMIZE THIS] Link to relevant resources.
-->

### For Usage Patterns
- See: @.claude/skills/[package-skill]/SKILL.md - Implementation patterns (+[X]K tokens)

### For Related Packages
- See: @../[related-package]/CLAUDE.md - [Description]

### For Deep Documentation
- **Complete API reference**: See [API-REFERENCE.md](./API-REFERENCE.md) (+[X]K tokens)
- **Migration guide**: See [MIGRATION.md](./MIGRATION.md) (+[X]K tokens)

---

<!--
TEMPLATE NOTES:

WHAT TO INCLUDE:
- Function signatures and parameters
- Type definitions
- Configuration options
- Error codes and handling
- Links to skills for usage patterns

WHAT NOT TO INCLUDE:
- Tutorials or walkthroughs (put in skills)
- Implementation details (put in technical CLAUDE.md)
- Complete examples (put in references/)
- Internal APIs (not public, don't document)

CUSTOMIZATION CHECKLIST:
- [ ] Replaced package name throughout
- [ ] Added installation command
- [ ] Documented all public exports
- [ ] Added type definitions
- [ ] Documented configuration
- [ ] Linked to relevant skill
- [ ] Removed template comments
-->
