# Skill Creation Guide

When and how to create skills that extend Claude Code's capabilities with domain knowledge.

## When to Create a Skill

### Create a Skill When:

**1. Knowledge is Reusable**
- Would benefit multiple projects
- Isn't tied to one codebase
- Represents transferable expertise

**2. Topic Has Depth**
- More than 200 lines of documentation potential
- Benefits from 3-tier structure (overview / details / reference)
- Has patterns, examples, and edge cases worth documenting

**3. Context Gets Lost**
- You keep re-explaining the same concepts
- Previous sessions' learnings aren't preserved
- Claude needs refreshing on the same topic

**4. Others Would Benefit**
- Team members could use this knowledge
- Future projects will need this
- It's a methodology worth sharing

### Don't Create a Skill When:

**1. It's Project-Specific**
- Configuration unique to one project
- Temporary constraints
- One-off requirements

**2. It's Simple**
- Less than 100 lines
- Single concept without depth
- Better as CLAUDE.md section

**3. It Changes Frequently**
- Requirements still evolving
- Architecture not stable
- Better to wait until settled

## The 3-Tier Architecture

Every skill should use progressive disclosure:

```
skill-name/
├── SKILL.md              # Tier 1: Always loaded (<500 lines)
├── [DETAIL].md           # Tier 2: Loaded on-demand
└── references/           # Tier 3: Deep dives
    └── [topic].md
```

### Tier 1: SKILL.md (Always Loaded)

**Target:** 300-500 lines (2,000-3,000 tokens)

**Must Include:**
1. Frontmatter with rich description
2. Decision tree / navigation table
3. Top 5-10 most common operations
4. Quick reference / cheat sheet
5. Links to Tier 2/3 with token costs

**Must NOT Include:**
- Complete API reference
- All examples
- Edge cases
- Historical context

### Tier 2: Root Files (On-Demand)

**Target:** <1,000 lines per file

**When to Use:**
- Frequently accessed but not every task
- Specific workflow that applies sometimes
- Detail that's needed weekly but not daily

**Examples:**
- `OPERATIONS.md` - Full operation catalog
- `PATTERNS.md` - Top 15 patterns
- `TROUBLESHOOTING.md` - Common issues

### Tier 3: references/ (Rarely Loaded)

**No Size Limit** - Optimize for completeness

**When to Use:**
- Deep dives
- Complete documentation
- Historical context
- Edge cases and exceptions

**Must Indicate:** Token cost in SKILL.md navigation

## Creating a New Skill

### Step 1: Gather Examples

Before writing, collect 5-10 concrete examples of:
- Questions users would ask
- Tasks the skill should handle
- Scenarios where this knowledge helps

**Example for "api-design" skill:**
```
1. "How should I structure my REST endpoints?"
2. "What status codes for this operation?"
3. "How to handle pagination?"
4. "What's the standard error format?"
5. "Should this be PUT or PATCH?"
```

### Step 2: Identify the 80/20

From your examples, identify:
- Which 20% of operations handle 80% of cases?
- What are the top 5 questions?
- What can stay in references?

**These top operations go in SKILL.md.**

### Step 3: Write the Frontmatter

The description is critical - it triggers skill activation.

**Good Description:**
```yaml
description: REST API design patterns and conventions
for building consistent, developer-friendly APIs.
Use when designing new endpoints, choosing HTTP
methods, structuring responses, handling errors,
implementing pagination, or reviewing API contracts.
Triggers on requests involving REST design, endpoint
structure, HTTP semantics, or API best practices.
```

**Bad Description:**
```yaml
description: API design guide.
```

### Step 4: Create Decision Tree

Help users navigate without loading everything:

```markdown
## Decision Tree

| I need to... | Go to... | Tokens |
|--------------|----------|--------|
| Design a new endpoint | [Stay here](#quick-start) | 0 |
| Choose HTTP method | [Stay here](#http-methods) | 0 |
| Handle errors | [ERRORS.md](ERRORS.md) | +2K |
| Implement pagination | [PAGINATION.md](PAGINATION.md) | +1K |
| Full REST reference | [references/rest-complete.md](references/rest-complete.md) | +8K |
```

### Step 5: Write Top Operations

Include copy-paste ready content for common tasks:

```markdown
## Quick Operations

### Create a New Endpoint

```typescript
// POST /resources - Create new resource
router.post('/resources', async (req, res) => {
  // Validate input
  // Create resource
  // Return 201 with created resource
});
```

### Standard Error Response

```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Human-readable description",
    "details": [...]
  }
}
```
```

### Step 6: Link to Deeper Content

Always show what's available and its cost:

```markdown
## More Information

- **Error Handling Deep Dive:** [ERRORS.md](ERRORS.md) (+2K tokens)
- **Pagination Patterns:** [PAGINATION.md](PAGINATION.md) (+1K tokens)
- **Complete REST Reference:** [references/rest-complete.md](references/rest-complete.md) (+8K tokens)
```

## Skill Patterns

### Pattern 1: Workflow Skill

For multi-step processes:

```markdown
## Workflow

### Step 1: [Action]
[Details]

### Step 2: [Action]
[Details]

### Step 3: [Action]
[Details]

## Variations
- For [scenario A], skip step 2
- For [scenario B], add [extra step]
```

### Pattern 2: Reference Skill

For lookup information:

```markdown
## Quick Reference

| Situation | Use |
|-----------|-----|
| [Case 1] | [Answer] |
| [Case 2] | [Answer] |

## Details

### [Category 1]
[Details]

### [Category 2]
[Details]
```

### Pattern 3: Decision Skill

For choosing between options:

```markdown
## Decision Tree

```
Is it X?
├── Yes → Use A
└── No → Is it Y?
    ├── Yes → Use B
    └── No → Use C
```

## When to Choose What

| Choose A when | Choose B when |
|---------------|---------------|
| [Condition] | [Condition] |
```

## Anti-Patterns

### 1. Everything in SKILL.md

**Problem:** 30K tokens loaded on every activation

**Solution:** Move 80% to references/, keep only essentials

### 2. No Decision Tree

**Problem:** Users must read everything to find answers

**Solution:** Add navigation table at top

### 3. Duplicate Content

**Problem:** Same info in SKILL.md and reference files

**Solution:** Single source of truth, link between files

### 4. Vague Description

**Problem:** Skill doesn't trigger when needed

**Solution:** Include specific triggers, scenarios, keywords

### 5. Too Broad

**Problem:** Skill tries to cover everything

**Solution:** Split into focused skills

## Using skill-documentation-architect

For skills documenting **technical implementations** (not workflows/methodologies), use the skill-documentation-architect:

```
/skill-creator
```

This creates skills with:
- Code location references
- Bug and issue tracking
- Lessons learned sections
- Cross-references to CLAUDE.md files

**Not for:** Workflow skills, methodology documentation, pure philosophy guides.

## Skill Maintenance

### When to Update

- New patterns emerge
- Edge cases discovered
- Mistakes corrected
- Better examples found

### Update Checklist

1. Check line counts (SKILL.md < 500?)
2. Verify links work
3. Update "last updated" date
4. Test decision tree accuracy
5. Refresh examples if outdated

### Retirement

When a skill is no longer needed:

1. Check for references to it
2. Update or remove references
3. Archive or delete the skill
4. Note in project CLAUDE.md if relevant
