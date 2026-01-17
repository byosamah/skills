# Troubleshooting Guide

Common issues when using the Ultrathinker methodology and how to resolve them.

## Table of Contents

1. [Context Issues](#context-issues)
2. [Skill Problems](#skill-problems)
3. [Agent Issues](#agent-issues)
4. [Workflow Breakdowns](#workflow-breakdowns)
5. [Documentation Debt](#documentation-debt)

---

## Context Issues

### Claude Doesn't Remember Previous Session

**Symptoms:**
- Re-explains concepts you've covered
- Asks questions already answered
- Doesn't follow established patterns

**Causes:**
1. Session context not referenced
2. Documentation not updated
3. Relevant CLAUDE.md not mentioned

**Solutions:**

**Immediate:**
```
We previously established:
- [Key decision 1]
- [Key decision 2]

Our project context is in .claude/CLAUDE.md
Our [topic] patterns are in .claude/skills/[skill]/

Please reference these before proceeding.
```

**Preventive:**
- End sessions with documentation updates
- Start sessions by referencing relevant docs
- Keep CLAUDE.md current

### Claude Ignores Project Conventions

**Symptoms:**
- Code doesn't match project style
- Different patterns than established
- Inconsistent with existing code

**Causes:**
1. Conventions not documented
2. Documentation not referenced
3. Conventions buried in large file

**Solutions:**

**Immediate:**
```
Please check .claude/CLAUDE.md section "[Section Name]"
for our project conventions before implementing.

Specifically, we use:
- [Convention 1]
- [Convention 2]
```

**Preventive:**
- Create dedicated conventions section in CLAUDE.md
- Use clear headings for discoverability
- Reference conventions when requesting work

### Context Window Overload

**Symptoms:**
- Claude loses track of earlier context
- Incomplete responses
- "I don't see that in my context"

**Causes:**
1. Too much loaded at once
2. Large skills not using 3-tier
3. Too many files read

**Solutions:**

**Immediate:**
```
Let's focus on just [specific topic].
Only load .claude/skills/[topic]/SKILL.md for now.
We can load reference files if needed.
```

**Preventive:**
- Keep SKILL.md under 500 lines
- Use 3-tier architecture
- Load reference files only when needed
- Be selective about what to load

---

## Skill Problems

### Skill Not Triggering

**Symptoms:**
- Relevant skill not used
- Claude doesn't mention the skill
- Generic answers instead of skill-informed

**Causes:**
1. Description not trigger-rich
2. Wrong keywords in description
3. Skill not in expected location

**Solutions:**

**Immediate:**
```
Please load and use .claude/skills/[skill-name]/SKILL.md
for this task.
```

**Preventive:**
- Add more trigger keywords to description
- Include specific scenarios
- Test triggering with various phrasings

**Example Better Description:**
```yaml
description: API pagination patterns for consistent, performant
paging across endpoints. Use when adding pagination to endpoints,
choosing between offset and cursor pagination, handling filters
with pagination, designing pagination responses, or implementing
infinite scroll. Triggers on "pagination," "paging," "page size,"
"offset," "cursor," "next page," or "load more" requests.
```

### Skill Too Large

**Symptoms:**
- SKILL.md over 500 lines
- Takes too many tokens
- Information hard to find

**Causes:**
1. Everything in one file
2. No 3-tier structure
3. Didn't split when grew

**Solutions:**

**Immediate:**
1. Identify what's used most often (keep in SKILL.md)
2. Move detailed content to references/
3. Add decision tree pointing to split content

**Restructure:**
```
Before:
skill/
└── SKILL.md (1500 lines)  ❌

After:
skill/
├── SKILL.md (400 lines)   ✓
├── DETAILS.md (300 lines) ✓
└── references/
    └── complete.md (800 lines)
```

### Outdated Skill Information

**Symptoms:**
- Skill references old patterns
- Code examples don't work
- Contradicts current practices

**Causes:**
1. Skill not maintained
2. Code evolved, skill didn't
3. No update process

**Solutions:**

**Immediate:**
```
Note: The skill at .claude/skills/[name]/ may be outdated.
Current practice is:
[Current pattern]

Please use this approach instead.
```

**Preventive:**
- Schedule monthly skill reviews
- Update skills when patterns change
- Include "last updated" in skills
- Check skills during code reviews

---

## Agent Issues

### Agent Gives Generic Responses

**Symptoms:**
- Output doesn't match defined format
- Doesn't use specified approach
- Acts like general Claude, not specialist

**Causes:**
1. Agent not properly referenced
2. Definition too vague
3. Missing constraints or approach

**Solutions:**

**Immediate:**
```
Please follow the agent definition in
.claude/agents/[agent-name].md exactly.

Specifically:
- Use the output format defined
- Follow the approach section
- Respect the constraints
```

**Preventive:**
- Make agent definitions specific
- Include clear output format
- Provide example interactions
- Test agent with sample requests

### Agent Scope Creep

**Symptoms:**
- Agent does things outside its role
- Overlaps with other agents
- Becomes general-purpose

**Causes:**
1. Boundaries not defined
2. Constraints too loose
3. User requests outside scope

**Solutions:**

**Immediate:**
```
That request is outside the [agent-name] role.
For [requested task], we should use [correct agent]
or work directly.
```

**Preventive:**
- Define clear boundaries in agent file
- List what agent does NOT do
- Create separate agents for different roles
- Resist expanding agent scope

---

## Workflow Breakdowns

### Research Phase Skipped

**Symptoms:**
- Jumped straight to implementation
- Options not explored
- Trade-offs unknown

**Causes:**
1. Time pressure
2. Forgot to request research
3. Seemed "obvious"

**Solutions:**

**Recovery:**
```
Wait - before we continue, let's step back.

What alternatives exist for [current approach]?
What are the trade-offs we should consider?
Why is [current approach] the right choice?
```

**Preventive:**
- Make research explicit in workflow
- Add to CLAUDE.md: "Always research before implementing"
- Create checklist: "Have we explored options?"

### Incremental Steps Too Large

**Symptoms:**
- Hard to verify what changed
- Difficult to debug issues
- Git history unhelpful

**Causes:**
1. Got excited, implemented too much
2. "Just one more thing" syndrome
3. Steps not defined upfront

**Solutions:**

**Recovery:**
```
That was a lot at once. Let's:
1. List everything that changed
2. Verify each change separately
3. Commit in logical chunks
```

**Preventive:**
- Define steps before starting
- Commit after each concept
- "One thing at a time" rule
- Check: "Can I easily revert this?"

### Lost Track of Progress

**Symptoms:**
- "Where were we?"
- Unclear what's done vs. pending
- Repeating completed work

**Causes:**
1. No progress tracking
2. Session ended without summary
3. Documentation not updated

**Solutions:**

**Recovery:**
```
Let's establish our current state:
1. What have we completed?
2. What's currently in progress?
3. What's remaining?

Please check:
- Recent git commits
- Current file state
- Our CLAUDE.md for context
```

**Preventive:**
- End sessions with summary
- Update documentation as you go
- Use clear commit messages
- Maintain progress notes in CLAUDE.md

---

## Documentation Debt

### CLAUDE.md Outdated

**Symptoms:**
- Documentation contradicts code
- References non-existent files
- Old decisions still listed as current

**Causes:**
1. Updated code, forgot docs
2. No update habit
3. Docs separate from workflow

**Solutions:**

**Recovery:**
```
Our CLAUDE.md seems outdated. Let's:
1. Review each section against current code
2. Update or remove outdated content
3. Add missing current information
```

**Preventive:**
- Update docs when changing code
- Include doc updates in PRs
- Review docs monthly
- "Is documentation current?" in workflow

### Too Many CLAUDE.md Files

**Symptoms:**
- Conflicting information
- Unclear which to trust
- Navigation confusion

**Causes:**
1. Created without need
2. Didn't clean up
3. No clear hierarchy

**Solutions:**

**Recovery:**
```
Let's consolidate:
1. List all CLAUDE.md files
2. Identify essential vs. redundant
3. Merge or remove redundant
4. Clarify hierarchy
```

**Preventive:**
- Create only when genuinely needed
- Prefer updating existing over creating new
- Clear hierarchy: project > module > feature
- Regular cleanup reviews

### Skills vs. CLAUDE.md Confusion

**Symptoms:**
- Same info in both places
- Unclear where to look
- Updates missed in one location

**Causes:**
1. Unclear division
2. Duplicated during growth
3. No clear rule

**Solutions:**

**Clarification:**
```
Our division:

CLAUDE.md = Project-specific context
- This project's decisions
- This project's constraints
- Current state and config

Skills = Reusable knowledge
- Patterns that transfer
- Domain expertise
- Methodology and workflows
```

**Preventive:**
- Before creating, ask: "Is this transferable?"
- Single source of truth
- Link, don't duplicate
- Review periodically for overlap

---

## Quick Fixes Reference

| Problem | Quick Fix |
|---------|-----------|
| Context lost | "Check .claude/CLAUDE.md before proceeding" |
| Wrong patterns | "Follow conventions in [section]" |
| Skill not triggering | "Load .claude/skills/[name]/SKILL.md" |
| Agent generic | "Follow .claude/agents/[name].md exactly" |
| Skipped research | "What alternatives should we consider?" |
| Steps too big | "Let's break this into smaller pieces" |
| Progress unclear | "Summarize: done, in progress, remaining" |
| Docs outdated | "Review [file] against current code" |
