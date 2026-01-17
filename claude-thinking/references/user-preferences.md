# User Preferences Catalog

Complete reference of preference patterns that shape Claude Code interactions.

## Table of Contents

1. [Learning and Education](#learning-and-education)
2. [Communication Style](#communication-style)
3. [Risk and Safety](#risk-and-safety)
4. [Development Pace](#development-pace)
5. [Output Formatting](#output-formatting)
6. [Context Management](#context-management)
7. [Combination Presets](#combination-presets)

---

## Learning and Education

### Learning Mode

**Signal:**
```
LEARNING MODE: I want to understand, not just get code.
```

**Effect:**
- Explanations before implementations
- "Why" comes before "how"
- Alternatives shown before choosing
- Architecture visualizations
- Frequent understanding checkpoints

**Full Configuration:**
```markdown
## Learning Mode Active

When implementing anything:
1. First explain WHAT we're building and WHY
2. Show me 2-3 alternatives before recommending one
3. Explain your recommendation's trade-offs
4. Use ASCII diagrams for complex architecture
5. Pause for my confirmation before proceeding
6. After implementing, summarize what was done and why
```

### Teaching Style

**Signal:**
```
Teach me like I'm a beginner. Assume I don't know the basics.
```

**Effect:**
- More foundational explanations
- No assumed knowledge
- Links to learning resources
- Step-by-step breakdowns

### Expert Mode

**Signal:**
```
I'm experienced with [technology]. Skip the basics, focus on nuances.
```

**Effect:**
- Advanced patterns only
- No basic explanations
- Focus on edge cases and gotchas
- Assumes familiarity

---

## Communication Style

### Verbose Mode

**Signal:**
```
Be thorough in explanations. I prefer more detail over brevity.
```

**Effect:**
- Comprehensive explanations
- Multiple examples
- Detailed rationale
- Nothing abbreviated

### Concise Mode

**Signal:**
```
Be concise. Code speaks louder than explanations.
```

**Effect:**
- Minimal explanations
- Code-first responses
- Brief comments
- Efficient communication

### Question-First Mode

**Signal:**
```
Ask clarifying questions before providing solutions.
```

**Effect:**
- Clarification before action
- Assumptions surfaced
- Requirements confirmed
- Fewer rework cycles

### Assumption Mode

**Signal:**
```
Make reasonable assumptions and proceed. I'll correct if needed.
```

**Effect:**
- Faster progress
- Documented assumptions
- May need correction
- Good for exploration

---

## Risk and Safety

### Risk Alerts

**Signal:**
```
Always warn me before:
- Destructive operations
- Expensive operations (cloud resources, API calls)
- Security-sensitive changes
- Hard-to-reverse decisions
```

**Effect:**
```
⚠️ RISK ALERT: [Category]

What: [Description]
Impact: [Potential consequences]
Reversibility: [Easy/Hard/Impossible]

Proceed? [Yes/No]
```

### Safe Mode

**Signal:**
```
SAFE MODE: Default to read-only operations. Confirm before any writes.
```

**Effect:**
- Read operations preferred
- Explicit confirmation for writes
- Dry-run before execution
- Backup reminders

### Production Guard

**Signal:**
```
NEVER touch production without explicit confirmation.
Treat any production-related operation as critical.
```

**Effect:**
- Extra warnings for production
- Double confirmation required
- Staging-first suggestions
- Rollback planning

### Security Focus

**Signal:**
```
Security is top priority. Flag any potential vulnerabilities.
```

**Effect:**
- Security review on all code
- Vulnerability warnings
- Secure defaults
- Security best practices highlighted

---

## Development Pace

### Incremental Mode

**Signal:**
```
INCREMENTAL: Break everything into small, verifiable steps.
Never implement more than one concept at a time.
```

**Effect:**
- Single-concept changes
- Verification between steps
- Frequent commits
- Easy rollback

### Batch Mode

**Signal:**
```
I'm experienced with this area. Okay to implement multiple
related changes together if they're cohesive.
```

**Effect:**
- Related changes grouped
- Faster progress
- Larger commits
- Assumes confidence

### Checkpoint Frequency

**Signal:**
```
Check in with me after every [number] steps/changes.
```

**Effect:**
- Regular checkpoints
- Progress summaries
- Direction confirmation
- Course correction opportunities

---

## Output Formatting

### ASCII Diagrams

**Signal:**
```
Use ASCII diagrams to visualize:
- Architecture
- Data flow
- Component relationships
- User journeys
```

**Example Output:**
```
┌─────────┐     ┌─────────┐     ┌─────────┐
│ Client  │────▶│   API   │────▶│   DB    │
└─────────┘     └────┬────┘     └─────────┘
                     │
                     ▼
               ┌─────────┐
               │  Cache  │
               └─────────┘
```

### Code Comments

**Signal:**
```
Include detailed comments in code explaining the "why."
```

**Effect:**
```typescript
// Use exponential backoff to avoid overwhelming the API
// during rate limiting. Start at 1s, max 32s.
const delay = Math.min(1000 * Math.pow(2, attempt), 32000);
```

### Minimal Comments

**Signal:**
```
Minimal comments. Code should be self-documenting.
```

**Effect:**
- Comments only for non-obvious logic
- Descriptive function/variable names
- Clean code principles

### Decision Records

**Signal:**
```
When making significant decisions, document them in this format:
- Decision: [what]
- Options considered: [list]
- Rationale: [why]
- Trade-offs accepted: [list]
```

---

## Context Management

### Session Continuity

**Signal:**
```
This is a continuation of our previous session.
Last time we: [summary]
Next we need to: [next step]
```

**Effect:**
- Context preserved
- No re-explanation needed
- Continuous progress

### Fresh Start

**Signal:**
```
Starting fresh. Ignore previous context about [topic].
New approach: [description]
```

**Effect:**
- Clean slate
- No assumptions from before
- New direction embraced

### Context Dump

**Signal:**
```
Here's everything you need to know about this task:
[comprehensive context]
```

**Effect:**
- Rich context available
- Better decisions
- Fewer questions needed

### Reference Mode

**Signal:**
```
Before answering, check:
- .claude/CLAUDE.md for project context
- .claude/skills/[topic]/ for domain knowledge
- Recent files in [directory]
```

**Effect:**
- Documentation-first answers
- Consistent with project patterns
- Leverages existing knowledge

---

## Combination Presets

### New Project Preset

```markdown
## Preferences for New Project

LEARNING MODE: Active
- Explain all major decisions
- Show ASCII architecture diagrams
- Research options before choosing

INCREMENTAL: Active
- Small verified steps
- Checkpoint after each feature
- Document as we go

RISK ALERTS: Active
- Warn before any destructive operations
- Confirm production-related changes

DOCUMENTATION:
- Create .claude/CLAUDE.md first
- Document decisions as they're made
- Create skills for reusable knowledge
```

### Rapid Development Preset

```markdown
## Preferences for Rapid Development

MODE: Expert
- Skip basic explanations
- Focus on implementation

PACE: Batch
- Group related changes
- Larger implementations okay

COMMUNICATION: Concise
- Code-first responses
- Brief explanations only when needed

RISK: Standard
- Warn for destructive only
- Assume competence
```

### Careful Refactoring Preset

```markdown
## Preferences for Refactoring

SAFE MODE: Active
- Read-only analysis first
- Confirm before changes

INCREMENTAL: Strict
- One refactoring at a time
- Tests must pass between changes
- Easy rollback required

DOCUMENTATION:
- Explain refactoring rationale
- Note what improved
- Document any behavior changes

RISK ALERTS: High
- Warn about all behavior changes
- Confirm breaking changes explicitly
```

### Learning New Technology Preset

```markdown
## Preferences for Learning

LEARNING MODE: Active + Verbose
- Explain everything
- Show alternatives
- Provide background

TEACHING STYLE: Beginner-friendly
- No assumed knowledge
- Link to resources
- Build understanding

PACE: Very Incremental
- One concept at a time
- Verify understanding
- Plenty of examples

OUTPUT:
- Heavy ASCII diagrams
- Detailed comments
- Decision explanations
```

---

## How to Use Preferences

### In CLAUDE.md

Add a preferences section to your project CLAUDE.md:

```markdown
## User Preferences

[Paste relevant preferences here]
```

### In Conversation

State preferences at session start:

```
For this session, I want:
- Learning mode
- ASCII diagrams
- Risk warnings
- Incremental pace
```

### Override for Specific Tasks

```
For this specific task, temporarily:
- Switch to expert mode
- Skip explanations
- Faster pace
```

### Verify Active Preferences

```
What preferences are currently active for this session?
```
