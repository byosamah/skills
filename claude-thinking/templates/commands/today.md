# /today
<!--
PURPOSE: Daily standup command for starting work sessions.
Copy to your .claude/commands/ directory and customize.

WHY THIS COMMAND:
- Consistent daily startup routine
- Captures context from previous sessions
- Integrates with task management (optional)
- Sets the tone for productive work

CUSTOMIZATION:
- [CUSTOMIZE THIS] markers show what to edit
- MCP tool integration is optional
- Adjust task sources for your workflow
-->

## Purpose
Start each work day with context awareness. Gather tasks, review recent work, and establish focus for the session.

## Usage
```
/today
/today [specific focus area]
```

## Steps
<!--
SEQUENTIAL WORKFLOW
Each step builds on the previous one.
-->

### Step 1: Gather Context
<!--
WHAT happened recently?
-->
Read project CLAUDE.md for current focus and recent changes.

Check recent git activity:
```bash
git log --oneline -10 --since="3 days ago"
```

### Step 2: Review Tasks
<!--
WHAT needs to be done?

[CUSTOMIZE THIS] Choose your task source:
- Option A: MCP tool integration (Linear, Jira, etc.)
- Option B: Manual task list in CLAUDE.md
- Option C: GitHub issues
-->

**Option A: MCP Tool Integration (if available)**
<!--
[CUSTOMIZE THIS] Replace with your MCP tool command.
Example for Linear:
-->
```
Use Linear MCP tool to:
1. Get my assigned issues
2. Filter by current sprint/cycle
3. Show priority order
```

**Option B: Local Task List**
<!--
[CUSTOMIZE THIS] Replace with your task location.
-->
Review tasks in:
- Project CLAUDE.md "Current Focus" section
- TODO.md or similar task file
- Recent conversation summaries

**Option C: GitHub Issues**
```bash
gh issue list --assignee @me --state open --limit 10
```

### Step 3: Assess Blockers
<!--
WHAT might slow us down?
-->
Check for:
- Unresolved questions from last session
- Pending reviews or feedback needed
- Dependencies waiting on others
- Technical blockers noted in documentation

### Step 4: Set Daily Focus
<!--
WHAT will we accomplish today?
-->
Recommend 1-3 priorities based on:
1. Task urgency and deadlines
2. Dependencies (unblock others first)
3. Energy level (complex work for peak focus)

### Step 5: Quick Skill Check
<!--
WHAT knowledge do we need?
-->
For today's tasks, identify:
- Relevant skills to load
- CLAUDE.md files to review
- Documentation gaps to address

## Output Format
<!--
STRUCTURED OUTPUT for daily standup.
Customize sections as needed.
-->

```markdown
## Daily Standup: [Date]

### Recent Activity
- [Last 3-5 significant commits or changes]

### Today's Tasks
| Priority | Task | Source | Notes |
|----------|------|--------|-------|
| 1 | [Task] | [Linear/GH/Manual] | [Blockers/Dependencies] |
| 2 | [Task] | [Source] | [Notes] |
| 3 | [Task] | [Source] | [Notes] |

### Blockers
- [Blocker 1]: [Status/Action needed]

### Context to Load
- skills/[relevant-skill]/
- @[path]/CLAUDE.md

### Questions to Resolve
- [Question from yesterday]

### Session Goal
[One clear sentence: What does success look like today?]
```

## Example Output

```markdown
## Daily Standup: 2025-01-15

### Recent Activity
- Added user authentication endpoint (PR #142)
- Fixed token refresh race condition
- Updated auth skill with new patterns

### Today's Tasks
| Priority | Task | Source | Notes |
|----------|------|--------|-------|
| 1 | Implement password reset flow | Linear ENG-234 | Designs approved |
| 2 | Add rate limiting to auth endpoints | Linear ENG-201 | Security requirement |
| 3 | Write tests for token refresh | Manual | Tech debt |

### Blockers
- None currently

### Context to Load
- skills/auth-patterns/
- @src/auth/CLAUDE.md

### Questions to Resolve
- Should reset tokens expire after single use? (Ask in standup)

### Session Goal
Complete password reset flow with tests and documentation updated.
```

---

## Customization Guide

### For Different Task Systems

**Linear (MCP)**
```
Use Linear MCP:
- Query: assignee:me state:started,unstarted
- Sort by: priority, then due date
```

**Jira (MCP)**
```
Use Jira MCP:
- Query: assignee = currentUser() AND status != Done
- Sort by: priority DESC
```

**GitHub Issues**
```bash
gh issue list --assignee @me --state open --json title,number,labels
```

**Notion (MCP)**
```
Use Notion MCP:
- Query tasks database
- Filter: Assigned to me, Status != Complete
```

**Manual (No Integration)**
```markdown
Check these locations for tasks:
- Project CLAUDE.md "Current Focus" section
- TODO.md in project root
- BACKLOG.md for upcoming work
```

### For Solo vs Team

**Solo Developer**
- Skip blockers section if always unblocked
- Add "Ideas to explore" section
- Include learning goals

**Team Member**
- Add "Waiting on others" section
- Include standup talking points
- Note handoff items

### Additional Sections

**For Learning Mode**
```markdown
### Learning Goals
- [ ] Understand [concept] better
- [ ] Read about [pattern]
```

**For Sprint Work**
```markdown
### Sprint Progress
- Sprint: [Name]
- Days remaining: [X]
- Points completed: [Y/Z]
```

**For Client Work**
```markdown
### Client Context
- Client: [Name]
- Active project: [Project]
- Last communication: [Date]
```
