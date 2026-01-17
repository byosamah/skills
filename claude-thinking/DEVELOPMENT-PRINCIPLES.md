# Development Principles

The core philosophies that make Claude Code collaboration effective.

## Principle 1: Research-First Development

Never implement without understanding. Research creates confidence.

### The Research Workflow

```
Request → Research → Evaluate → Decide → Implement → Document
         ↑                                    |
         └────────────────────────────────────┘
                    (Lessons Learned)
```

### What Research Looks Like

**Before:** "Add user authentication"
**Research:**
1. What authentication patterns exist for this stack?
2. What are the trade-offs (sessions vs JWT vs OAuth)?
3. What are our specific constraints (scalability, security, UX)?
4. What do similar projects use?
5. What's the maintenance burden of each option?

**After:** "Implement JWT with refresh tokens because [reasons]"

### Research Prompts

```
Before we implement [feature], help me understand:
1. What approaches exist for this?
2. What are the trade-offs of each?
3. Given my constraints [list], which fits best?
4. What are the gotchas I should know about?
```

### Research Documentation

Capture research in your skill or CLAUDE.md:

```markdown
## Authentication Decision

**Options Considered:**
1. Session-based - Simple but stateful
2. JWT - Stateless but complex refresh
3. OAuth - Delegated but overkill for our scale

**Decision:** JWT with refresh token rotation

**Rationale:**
- Need stateless for horizontal scaling
- Security requires token rotation
- Team has JWT experience

**Trade-offs Accepted:**
- More complex than sessions
- Need token refresh logic
- Storage for refresh token blacklist
```

## Principle 2: Incremental Development

Small steps with verification beat big leaps with hope.

### Why Incremental Works

- Each step is verifiable
- Mistakes are caught early
- Understanding builds progressively
- Easy to course-correct
- Git history tells a story

### Incremental Patterns

**Bad: Big Bang**
```
"Build me a complete e-commerce platform with users, products,
orders, payments, inventory, and admin dashboard."
```

**Good: Incremental**
```
Step 1: "Let's start with the data model. What entities do we need?"
Step 2: "Implement the User entity with registration"
Step 3: "Add the Product entity"
Step 4: "Create the Order entity linking Users and Products"
Step 5: [Continue...]
```

### Checkpoint Questions

Use these between steps:

```
Before we continue:
1. Does this match your understanding?
2. Any concerns about the approach?
3. Should we adjust anything?
4. Ready for the next step?
```

### Commit Strategy

Each increment should be a commit:

```
feat: add User entity and registration
feat: add Product entity with validation
feat: add Order entity with user relationship
feat: implement cart functionality
feat: add checkout flow
```

## Principle 3: Learning Mode

Understanding > Speed. Learning compounds.

### Activating Learning Mode

Add to your CLAUDE.md or state in conversation:

```
LEARNING MODE ACTIVE

For every implementation:
- Explain WHY before HOW
- Show alternatives I'm not choosing
- Use ASCII diagrams for architecture
- Pause for confirmation on major decisions
- Warn about risks and trade-offs
```

### Learning Mode Signals

When active, Claude should:

| Normal | Learning Mode |
|--------|---------------|
| "Here's the code" | "Here's what we're doing and why..." |
| Jump to implementation | Explain options first |
| Minimal comments | Rich explanations |
| Fast output | Thoughtful pace |
| Code only | Code + ASCII diagrams |

### ASCII Diagrams

Request these to visualize architecture:

```
Show me an ASCII diagram of:
- The data flow for this feature
- How these components interact
- The user journey through this process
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

### Understanding Checkpoints

Request these at decision points:

```
Before we proceed:
- Does this make sense?
- Should I explain anything differently?
- Any questions about this approach?
```

## Principle 4: Context is King

Well-structured context enables remarkable results.

### Context Hierarchy

```
Global (~/.claude/CLAUDE.md)
    ↓
Project (.claude/CLAUDE.md)
    ↓
Module (src/feature/CLAUDE.md)
    ↓
Skills (loaded on-demand)
    ↓
Conversation (current session)
```

### Context Maintenance

**Session Start:**
```
Starting work on [feature].
Relevant context: [link to CLAUDE.md sections]
Previous session: [brief summary if continuing work]
```

**During Work:**
- Update documentation as you learn
- Capture decisions when made (not later)
- Note issues and workarounds

**Session End:**
```
Before we end, let's capture:
1. What we accomplished
2. Decisions made and why
3. Issues encountered
4. What should be documented
5. What's next
```

### Context Quality Indicators

**Good Context:**
- Specific file paths
- Clear constraints
- Explicit preferences
- Links to related info
- Decision rationale

**Poor Context:**
- Vague descriptions
- Implicit assumptions
- Missing constraints
- No history
- Unclear preferences

## Principle 5: Documentation as Investment

Documentation is not overhead - it's compound interest.

### The Documentation Paradox

- "I'll document it later" → Never happens
- "This is obvious" → Not in 6 months
- "I'll remember" → You won't
- "Just read the code" → Code doesn't explain why

### Document When

- **Decisions:** As you make them
- **Issues:** When you encounter them
- **Solutions:** When you find them
- **Patterns:** When they emerge
- **Mistakes:** When you correct them

### Documentation Locations

| What | Where |
|------|-------|
| Project context | .claude/CLAUDE.md |
| Module specifics | src/module/CLAUDE.md |
| Reusable knowledge | .claude/skills/ |
| Session learnings | Update relevant docs |

### Minimum Viable Documentation

Even if brief, capture:

```markdown
## [Topic]

**Decision:** [What was decided]
**Why:** [Brief rationale]
**Alternatives:** [What we didn't choose]
**Date:** [When]
```

## Principle 6: Risk Awareness

Anticipate and communicate risks before they become problems.

### Risk Categories

**Data Risks:**
- Destructive operations
- Migrations
- Data transformations

**Cost Risks:**
- Cloud resources
- API calls
- Compute-intensive operations

**Security Risks:**
- Authentication changes
- Permission modifications
- Secret handling

**Reversibility Risks:**
- Hard to undo
- Affects production
- Dependencies on change

### Risk Communication

Request explicit warnings:

```
For any operation that could:
- Delete or modify data
- Cost money
- Affect security
- Be hard to reverse
Warn me BEFORE proceeding.
```

**Warning Format:**
```
⚠️ RISK ALERT: [Category]

What: [Description of risky operation]
Impact: [What could go wrong]
Reversibility: [Easy/Hard/Impossible to undo]
Recommendation: [Proceed/Pause/Reconsider]

Proceed? [Yes/No]
```

### Safe Defaults

- Prefer read before write
- Backup before delete
- Dry-run before execute
- Staging before production

## Principle 7: Proactive Skill Usage

Skills are force multipliers - use them.

### When to Invoke Skills

- **Starting work in a domain:** Load relevant skill
- **Facing a decision:** Check if skill has guidance
- **Documenting learnings:** Update skill for future
- **Repeating explanations:** Create a skill

### Skill Discovery

```
What skills do I have that might help with [task]?
```

### Skill Creation Triggers

Create a skill when you notice:
- Explaining the same thing twice
- "I wish I had documentation for..."
- "Future me will forget this"
- "The team keeps asking about..."

## Applying the Principles

### New Project Setup

1. Create minimal CLAUDE.md (Principle 4)
2. Enable learning mode (Principle 3)
3. Research before building (Principle 1)
4. Build incrementally (Principle 2)
5. Document as you go (Principle 5)

### Existing Project Onboarding

1. Read existing CLAUDE.md files (Principle 4)
2. Request overview with diagrams (Principle 3)
3. Ask about risks and gotchas (Principle 6)
4. Start with small changes (Principle 2)

### Complex Feature Development

1. Research options (Principle 1)
2. Create/update skill if reusable (Principle 7)
3. Break into increments (Principle 2)
4. Get checkpoints on each step (Principle 3)
5. Document decisions (Principle 5)
6. Note risks before proceeding (Principle 6)
