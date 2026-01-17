# Workflow Examples

Complete case studies demonstrating the Ultrathinker methodology in action.

## Table of Contents

1. [New Project Setup](#example-1-new-project-setup)
2. [Adding a Complex Feature](#example-2-adding-a-complex-feature)
3. [Debugging with Methodology](#example-3-debugging-with-methodology)
4. [Creating a Domain Skill](#example-4-creating-a-domain-skill)
5. [Team Onboarding](#example-5-team-onboarding)

---

## Example 1: New Project Setup

### Scenario
Starting a new Node.js API project for a task management application.

### Session 1: Research and Setup

**User:**
```
I want to build a task management API. Before we start coding,
help me understand my options. I'm in LEARNING MODE.
```

**Claude:** [Explains Node.js framework options: Express, Fastify, Nest.js, Hapi]

**User:**
```
Given that:
- I'm learning Node.js (not expert)
- Team is small (2 people)
- Need to ship MVP in 4 weeks
Which would you recommend and why?
```

**Claude:** [Recommends Express with rationale - mature ecosystem, learning resources, simple to start]

**User:**
```
That makes sense. Now let's set up the project structure.
Create the initial .claude/ directory with a CLAUDE.md.
```

**Result:** Initial CLAUDE.md created:

```markdown
# TaskFlow API

## Purpose
RESTful API for task management with team collaboration.

## Tech Stack
- Runtime: Node.js 20
- Framework: Express
- Database: PostgreSQL + Prisma
- Auth: JWT
- Testing: Jest

## Development Mode
LEARNING MODE ACTIVE
- Explain decisions before implementing
- Use ASCII diagrams for architecture
- Pause at decision points

## Project Structure
src/
├── routes/      # API endpoints
├── services/    # Business logic
├── models/      # Prisma models
└── middleware/  # Auth, validation

## Key Decisions
- Express over Fastify: Better learning resources, team familiarity
- PostgreSQL: Relational data, team knows SQL
- JWT: Stateless auth for future scaling
```

### Session 2: First Feature Incrementally

**User:**
```
Let's implement user registration. But let's do this incrementally.
What should we build first?
```

**Claude:**
```
Let's break this into steps:

1. Database schema for User
2. Prisma model and migration
3. Registration endpoint (POST /users)
4. Input validation
5. Password hashing
6. Tests

Ready to start with Step 1?
```

[Continues incrementally with checkpoints between each step]

### Key Methodology Elements Used

- [x] Research-first (framework selection)
- [x] Learning mode active
- [x] CLAUDE.md established
- [x] Incremental development
- [x] Checkpoints between steps
- [x] Decisions documented

---

## Example 2: Adding a Complex Feature

### Scenario
Adding real-time notifications to an existing project.

### Phase 1: Research

**User:**
```
I need to add real-time notifications to my Express app.
Before implementing, help me understand my options.
Current stack: Express, PostgreSQL, deployed on Heroku.
```

**Claude:**
```
Options for real-time in your stack:

1. Socket.io
   Pros: Simple API, fallback support, rooms
   Cons: Stateful, scaling complexity on Heroku

2. Server-Sent Events (SSE)
   Pros: Simple, HTTP-based, no websocket
   Cons: One-way only, browser limits

3. Polling
   Pros: Simplest, works everywhere
   Cons: Latency, server load

4. Third-party (Pusher, Ably)
   Pros: Managed, scales easily
   Cons: Cost, dependency

Given Heroku + simplicity needs, want me to elaborate on any?
```

**User:**
```
Tell me more about Socket.io vs Pusher trade-offs
specifically for Heroku with small user base (100-500 users).
```

[Claude provides detailed analysis]

**User:**
```
Let's go with Socket.io. Document this decision in our
CLAUDE.md and create a skill for real-time patterns.
```

### Phase 2: Skill Creation

**Created skill:** `.claude/skills/real-time-notifications/SKILL.md`

```markdown
---
name: real-time-notifications
description: Real-time notification patterns using Socket.io
with Express. Use when implementing websockets, live updates,
real-time features, or notification systems.
---

# Real-Time Notifications

## Quick Start

### Server Setup
[Code example]

### Client Connection
[Code example]

## Architecture

```
┌─────────┐     ┌─────────┐     ┌─────────┐
│ Client  │◀───▶│ Socket  │◀───▶│ Express │
└─────────┘     │ Server  │     │   API   │
                └────┬────┘     └────┬────┘
                     │               │
                     └───────┬───────┘
                             ▼
                       ┌─────────┐
                       │   DB    │
                       └─────────┘
```

## Decision Record
- Socket.io over Pusher: Cost savings, learning opportunity
- Socket.io over SSE: Need bi-directional communication
- Accepted trade-off: Manual scaling on Heroku
```

### Phase 3: Incremental Implementation

**User:**
```
Now implement Socket.io incrementally. What's step 1?
```

**Claude:**
```
Step 1: Add Socket.io to Express server (no features yet)
- Install dependencies
- Integrate with existing Express app
- Verify connection works
- Add to CLAUDE.md architecture section

Shall I proceed?
```

[Implementation continues in small steps with verification at each]

### Key Methodology Elements Used

- [x] Research before implementation
- [x] Trade-off analysis
- [x] Decision documented
- [x] Skill created for reuse
- [x] ASCII architecture diagram
- [x] Incremental implementation

---

## Example 3: Debugging with Methodology

### Scenario
Production bug: Users randomly logged out.

### Phase 1: Information Gathering

**User:**
```
URGENT: Users reporting random logouts. Help me debug this systematically.
Current auth: JWT stored in localStorage, 1-hour expiry with refresh tokens.
```

**Claude:**
```
Let's gather information before hypothesizing:

1. When did this start? (recent deploy?)
2. Pattern? (certain users, times, actions?)
3. Any error logs?
4. Client-side or server-side logout?

Also, show me your:
- Token refresh logic
- Token validation middleware
- Recent changes to auth files

What information do you have?
```

### Phase 2: Systematic Investigation

**User:**
```
Started after deploy 3 days ago. No pattern I can see.
Here's the refresh logic: [code]
```

**Claude:**
```
I see a potential issue. Before diving in, let me diagram the current flow:

Expected:
┌────────┐    token    ┌────────┐
│ Client │───────────▶│ Server │ Token valid? ─▶ Proceed
└────────┘             └────────┘
    │                       │
    │ 401 Unauthorized     │ Token expired
    │◀──────────────────────
    │
    ▼ Refresh
┌────────┐  refresh   ┌────────┐
│ Client │───────────▶│ Server │ New tokens ──▶ Retry
└────────┘             └────────┘

Question: In your code, what happens when the refresh request
itself gets a 401? I see potential for infinite loop or logout.
```

### Phase 3: Root Cause and Fix

[Investigation continues with targeted questions until bug found: race condition in concurrent requests during token refresh]

**User:**
```
You found it! The refresh lock wasn't working properly.
Document this in our auth skill as a lesson learned.
```

**Added to skill:**
```markdown
## Lessons Learned

### Race Condition in Token Refresh (2024-01-15)

**Symptom:** Random user logouts
**Root Cause:** Multiple concurrent requests triggering simultaneous refresh
**Fix:** Implemented refresh lock with queue

**Code Pattern:**
[Solution code]

**Prevention:** Always use refresh lock when implementing token refresh
```

### Key Methodology Elements Used

- [x] Systematic information gathering
- [x] Research before hypothesis
- [x] ASCII diagram to visualize flow
- [x] Documented lesson learned
- [x] Updated skill for future reference

---

## Example 4: Creating a Domain Skill

### Scenario
Team keeps asking about pagination patterns. Time for a skill.

### Phase 1: Identify the Need

**User:**
```
I keep explaining our pagination pattern to teammates.
Should this be a skill?
```

**Claude:**
```
Skill decision checklist:

✅ Knowledge is reusable (pagination is universal)
✅ Topic has depth (multiple patterns, edge cases)
✅ Context gets lost (re-explaining to team)
✅ Others would benefit (team needs it)

Yes, this should be a skill. Want me to help create it?

First, let's gather examples:
1. What pagination requests have you gotten?
2. What patterns does your API currently use?
3. What questions do people ask most?
```

### Phase 2: Gather Examples

**User:**
```
Questions I get:
- How do I add pagination to my endpoint?
- What's the response format?
- How do I handle filters with pagination?
- Should I use offset or cursor?
```

### Phase 3: Create Skill

**Created:** `.claude/skills/pagination-patterns/SKILL.md`

```markdown
---
name: pagination-patterns
description: API pagination patterns for consistent, performant
paging across endpoints. Use when adding pagination to endpoints,
choosing between offset and cursor pagination, handling filters
with pagination, or standardizing pagination responses.
---

# Pagination Patterns

## Decision Tree

| Scenario | Use |
|----------|-----|
| Simple list, small data | Offset pagination |
| Large dataset, real-time | Cursor pagination |
| Need page jumping | Offset pagination |
| Need consistency | Cursor pagination |

## Quick Start: Add Pagination

### Offset Pagination (Default)

```typescript
// Route
router.get('/items', async (req, res) => {
  const page = parseInt(req.query.page) || 1;
  const limit = parseInt(req.query.limit) || 20;
  const offset = (page - 1) * limit;

  const [items, total] = await Promise.all([
    db.items.findMany({ skip: offset, take: limit }),
    db.items.count()
  ]);

  res.json({
    data: items,
    pagination: {
      page,
      limit,
      total,
      totalPages: Math.ceil(total / limit)
    }
  });
});
```

## Response Format

Always return:
```json
{
  "data": [...],
  "pagination": {
    "page": 1,
    "limit": 20,
    "total": 150,
    "totalPages": 8
  }
}
```

## With Filters

[Example code showing filters + pagination]

## Cursor Pagination

For large datasets: [Link to references/cursor-pagination.md]
```

### Key Methodology Elements Used

- [x] Used skill decision checklist
- [x] Gathered concrete examples first
- [x] Identified 80/20 (most common use case)
- [x] Created decision tree
- [x] 3-tier structure (overview in SKILL.md, details in references)

---

## Example 5: Team Onboarding

### Scenario
New developer joining the project. Using methodology for effective onboarding.

### Phase 1: Context Setup

**User:**
```
New dev joining tomorrow. Help me prepare a proper onboarding
using our documentation structure.
```

**Claude:**
```
Let's create an onboarding path using existing docs:

Onboarding Flow:
1. Project overview (.claude/CLAUDE.md)
2. Architecture diagram (in CLAUDE.md)
3. Development workflow (.claude/skills/dev-workflow/)
4. Key skills to review:
   - authentication (security patterns)
   - api-design (endpoint conventions)
   - testing (test patterns)
5. First task (simple bug fix with pairing)

Should I create an onboarding checklist document?
```

### Phase 2: Create Onboarding Path

**Created:** `.claude/agents/onboarding-guide.md`

```markdown
# Onboarding Guide Agent

## Role
Guide new team members through project onboarding systematically.

## Onboarding Path

### Day 1: Orientation
- [ ] Read .claude/CLAUDE.md (project context)
- [ ] Review architecture diagram
- [ ] Set up local development
- [ ] Run tests successfully

### Day 2: Codebase
- [ ] Walk through src/ structure
- [ ] Review skills/authentication/
- [ ] Review skills/api-design/
- [ ] Understand our patterns

### Day 3: First Task
- [ ] Pick simple bug from backlog
- [ ] Pair with experienced dev
- [ ] Follow PR process
- [ ] Celebrate first merge!

## Questions to Expect
- "Where is [X] handled?" → Check CLAUDE.md sections
- "How do we do [Y]?" → Check relevant skill
- "Why did we choose [Z]?" → Check decision records
```

### Key Methodology Elements Used

- [x] Leveraged existing documentation
- [x] Created structured path
- [x] Used agent pattern for guidance
- [x] Incremental onboarding (day by day)
- [x] Built on existing skills

---

## Pattern Summary

Every workflow example demonstrates:

1. **Research First** - Understand before acting
2. **Document Decisions** - Capture the "why"
3. **Build Incrementally** - Small verified steps
4. **Create Skills** - When knowledge is reusable
5. **Maintain Context** - Update docs as you go
6. **Use Checkpoints** - Verify understanding
