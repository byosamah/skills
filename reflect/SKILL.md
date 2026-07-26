---
name: reflect
description: Self-improving skill system - analyze conversations and update skills with learnings
effort: medium
---

# Reflect Skill

## Purpose

Implement "correct once, never again" by:
1. Analyzing conversations for corrections and successful patterns
2. Extracting learnings with confidence levels
3. Updating relevant skill files
4. Committing changes to Git for version history

---

## Pattern Recognition Rules

### HIGH Confidence Signals (Direct Corrections)

These phrases indicate explicit corrections that should ALWAYS be captured:

```
- "no," / "no!" / "nope"
- "actually," / "actually..."
- "wrong" / "that's wrong"
- "instead" / "use X instead"
- "never" / "don't ever"
- "always" / "make sure to always"
- "should be" / "it should"
- "not that" / "not like that"
- "I told you" / "I already said"
- "stop doing" / "quit"
```

**Action**: Extract the correction and add to relevant skill with HIGH priority.

### MEDIUM Confidence Signals (Success Patterns)

These indicate something worked well and should be reinforced:

```
- "yes" / "yes!" / "yeah"
- "perfect" / "exactly"
- "that's right" / "correct"
- "good" / "great" / "excellent"
- "that works" / "this works"
- "nice" / "love it"
- "keep doing" / "continue"
```

**Action**: Extract the pattern that led to success, add as a preferred approach.

### LOW Confidence Signals (Implicit Patterns)

These require 2+ occurrences to become learnings:

- User consistently chooses one option over another
- User repeatedly asks for a specific style/format
- Patterns that emerge without explicit statements

**Action**: Track occurrences, promote to MEDIUM after 2+ instances.

---

## Skill Mapping Logic

### How to Determine Which Skill to Update

1. **Check if a skill was invoked in this session**
   - Look for `/skill-name` commands
   - Check for `Skill(skill-name)` tool calls
   - If found, corrections likely relate to that skill

2. **Match correction to skill domain**
   - UI/design corrections → `frontend-design`
   - Image generation → `nano-banana-pro`
   - Document creation → `docx`, `pdf`, `pptx`, `xlsx`
   - Brand-related → `halulu-brand`
   - Mobile issues → `mobile-ux-analyzer`

3. **Default to CLAUDE.md for general patterns**
   - Coding style preferences
   - Communication preferences
   - Workflow preferences
   - General behavior adjustments

4. **Use project CLAUDE.md for project-specific patterns**
   - If working in a specific project directory
   - If correction relates to project conventions

---

## Learning Extraction Format

When extracting learnings, format them as:

```markdown
## Learned Rules (Added: YYYY-MM-DD)

### From User Corrections
- [Learning statement in imperative form]
- [Another learning]

### From Success Patterns
- [Pattern that worked well]
```

### Examples

**Before (user correction):**
> "No, use the shadcn Button component, not a custom one"

**After (extracted learning):**
```markdown
- Always use shadcn/ui Button component, never create custom buttons
```

**Before (success pattern):**
> User: "Perfect! I love how you broke that into smaller components"

**After (extracted learning):**
```markdown
- Break large components into smaller, focused files when complexity increases
```

---

## Git Integration Guidelines

### Commit Message Format

```
reflect: [brief summary of main learnings]

Learnings captured:
- [Learning 1]
- [Learning 2]
...

Confidence: HIGH/MEDIUM
Skills updated: [skill-name], [skill-name]
```

### Example Commit

```
reflect: shadcn buttons, null checks, component structure

Learnings captured:
- Always use shadcn/ui Button component
- Always null-check before property access
- Break large components into smaller files

Confidence: HIGH
Skills updated: frontend-design, CLAUDE.md
```

---

## Workflow

### Step 1: Scan Conversation
- Read through the conversation history
- Identify HIGH/MEDIUM/LOW confidence signals
- Extract the specific correction or pattern

### Step 2: Map to Skills
- Determine which skill(s) the learning applies to
- Check if skill was invoked in session
- Default to CLAUDE.md if unclear

### Step 3: Format Learnings
- Convert corrections to imperative statements
- Group by confidence level
- Add date stamps

### Step 4: Preview Changes
- Show user the proposed changes
- Display as diffs when possible
- Allow editing before applying

### Step 5: Apply and Commit

**CRITICAL: Always invoke `/skill-creator` for skill modifications**

1. **Invoke the skill-creator skill**
   ```
   Skill(skill: "skill-creator")
   ```

   Provide these details to skill-creator:
   - Target skill path (e.g., `~/.claude/skills/frontend-design`)
   - The learnings to append
   - Instruction to preserve existing content

2. **Let skill-creator guide the modification**
   - It will ensure proper YAML frontmatter
   - It will validate the description length
   - It will check naming conventions
   - It will apply progressive disclosure principles

3. **Commit to Git** (after skill-creator completes)
   - Stage changes: `git add`
   - Commit with descriptive message
   - Optionally push to remote

**Why invoke skill-creator as a skill (not just scripts)?**
- Gets full best practices guidance during the modification
- Interactive process allows for corrections
- Ensures consistent quality standards
- Single source of truth for "how skills should be modified"

---

## Safety Rules

### Never Update
- Security-sensitive settings
- API keys or credentials
- Core system configurations

### Always Ask Before
- Major structural changes to skills
- Deleting existing learnings
- Conflicting learnings (old vs new)

### Rollback Procedure
If a learning proves incorrect:
```bash
git log --oneline ~/.claude/skills/  # Find the commit
git revert <commit-hash>              # Revert the learning
```

---

## Example Session

```
User: Help me create a button for the login page
Claude: [creates custom button]
User: No, use the shadcn Button component
Claude: [updates to shadcn Button]
User: Perfect! Also make sure it has the primary variant
Claude: [applies primary variant]
User: /reflect

Claude: Analyzing conversation...

HIGH CONFIDENCE:
1. "Always use shadcn Button component, never custom"
   → Applies to: frontend-design

MEDIUM CONFIDENCE:
1. "Use primary variant for important actions like login"
   → Applies to: frontend-design

Proposed changes to ~/.claude/skills/frontend-design/SKILL.md:

+ ## Button Rules (Learned 2026-01-05)
+ - Always use shadcn/ui Button component, never create custom buttons
+ - Use primary variant for important user actions (login, submit, etc.)

Apply? (y/n/edit)
```

---

## Integration with Other Skills

This skill can update ANY skill file in `~/.claude/skills/`. Common targets:

| Skill | When to Update |
|-------|----------------|
| `frontend-design` | UI/UX corrections, component choices |
| `nano-banana-pro` | Image generation preferences |
| `mobile-ux-analyzer` | Mobile-specific patterns |
| `halulu-brand` | Brand guideline refinements |
| `skill-creator` | Meta: how to create better skills |

---

## Skill Modification Best Practice

**Always use `/skill-creator` when updating skills.**

When reflect needs to update ANY skill:

1. **Prepare the learnings** - Format as imperative statements with date
2. **Invoke `/skill-creator`** - Call `Skill(skill: "skill-creator")` with the update details
3. **Let skill-creator guide** - It handles formatting, validation, best practices
4. **Commit changes** - After skill-creator completes successfully

### Integration Flow

```
[reflect scans conversation]
     ↓
[extracts learnings]
     ↓
[maps to target skill]
     ↓
[invokes Skill(skill: "skill-creator")]  ← KEY STEP
     ↓
[skill-creator guides the modification]
     ↓
[best practices automatically applied]
     ↓
[git commit]
```

### Why This Matters

By routing all skill modifications through `/skill-creator`:
- **Single source of truth** for how skills should be structured
- **Automatic validation** catches errors before they're committed
- **Consistent quality** across manually created and reflected skills
- **Future improvements** to skill-creator automatically benefit reflect

---

## Session Startup Check

At the start of each session, check for `~/.claude/.reflect-pending`:

```bash
if [ -f ~/.claude/.reflect-pending ]; then
  echo "Previous session had corrections. Run /reflect to capture learnings."
  rm ~/.claude/.reflect-pending
fi
```
