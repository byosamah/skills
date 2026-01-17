# CLAUDE.md Patterns Reference

> **Read When**: Creating new CLAUDE.md files or understanding the complete pattern system
> **Last Updated**: 2025-12-30
> **Token Cost**: ~4K tokens

Complete examples of every CLAUDE.md pattern for different purposes and locations.

---

## Quick Reference

| Pattern | Purpose | Location | Jump To |
|---------|---------|----------|---------|
| Navigation Hub | Task routing, links to everything | Root `/CLAUDE.md` | [Section](#pattern-1-navigation-hub) |
| API Reference | Package APIs only | `/packages/*/CLAUDE.md` | [Section](#pattern-2-api-reference) |
| Technical Implementation | Feature implementation details | `/src/*/CLAUDE.md` | [Section](#pattern-3-technical-implementation) |
| Auto-Loading Component | Auto-loads when in directory | `/sdk/src/*/CLAUDE.md` | [Section](#pattern-4-auto-loading-component) |
| Cross-Reference Syntax | Linking between files | All files | [Section](#cross-reference-syntax-guide) |
| Token Cost Patterns | Indicating token costs | All files | [Section](#token-cost-patterns) |

---

## Required Header Pattern

Every CLAUDE.md file MUST start with this header:

```markdown
> **Read When**: [specific scenario that triggers reading this file]
> **Last Updated**: [YYYY-MM-DD]
```

For auto-loading files, use this variant:

```markdown
> **Auto-loaded**: When working in `[directory path]` directory
> **Last Updated**: [YYYY-MM-DD]
```

---

## Pattern 1: Navigation Hub

**Purpose**: Root-level file that routes developers to the right documentation quickly.

**Location**: `/CLAUDE.md` (project root)

**Token Target**: <500 lines

### Complete Example

```markdown
> **Read When**: Starting any work on this project or need to find documentation
> **Last Updated**: 2025-12-30

# Project: Agent Builder

A platform for building and deploying AI agents with real-time collaboration.

## Navigation Index

| Your Task | Read First | Then Read | Token Cost |
|-----------|-----------|-----------|------------|
| Quick bug fix | (stay here) | - | 0 |
| Adding an agent | @Agent-Builder/CLAUDE.md | @sdk/src/core/CLAUDE.md | +2K |
| Database changes | @src/db/CLAUDE.md | DATABASE.md | +8K |
| Authentication work | @src/auth/CLAUDE.md | @.claude/skills/auth/ | +3K |
| SDK development | @sdk/src/core/CLAUDE.md | (auto-loads) | +1K |
| Understanding architecture | @docs/architecture/CLAUDE.md | - | +5K |
| API client work | @packages/api-client/CLAUDE.md | - | +2K |

## Tech Stack
- Backend: Node.js + Express + TypeScript
- Database: PostgreSQL + Prisma ORM
- Real-time: Socket.io
- SDK: Python + TypeScript

## Current Focus
- Building agent lifecycle management
- Implementing tool registration system

## Cross-References
- See: @Agent-Builder/CLAUDE.md - Agent building overview
- See: @sdk/CLAUDE.md - SDK documentation
- See: @.claude/skills/api-design/SKILL.md - REST conventions
- See: @.claude/skills/auth-patterns/SKILL.md - Authentication patterns

## Key Directories
- `sdk/src/core/` - Core SDK components
- `packages/` - Published npm packages
- `features/` - Feature implementations

## User Preferences
LEARNING MODE: Explain decisions before implementing.
Use ASCII diagrams for architecture discussions.
```

### Key Elements

1. **Read When header** - Always first
2. **Navigation Index** - Task-based routing table with token costs
3. **Cross-References** - Using `@filename` syntax
4. **Token costs** - Indicated for each linked file

---

## Pattern 2: API Reference

**Purpose**: Package-level documentation focused on public APIs only.

**Location**: `/packages/[package-name]/CLAUDE.md`

**Token Target**: <800 lines

### Complete Example

```markdown
> **Read When**: Using or modifying the API client package
> **Last Updated**: 2025-12-30

# API Client Package

**This file contains API reference only.** For implementation patterns, see @.claude/skills/api-client/.

## Installation

```bash
npm install @project/api-client
```

## Public API

### createClient(config)

Initialize the API client.

```typescript
const client = createClient({
  baseUrl: 'https://api.example.com',
  apiKey: process.env.API_KEY,
  timeout: 5000
});
```

**Parameters:**
- `baseUrl` (string, required) - API base URL
- `apiKey` (string, required) - Authentication key
- `timeout` (number, optional) - Request timeout in ms, default 10000

### client.get(path, options?)

Make a GET request.

```typescript
const users = await client.get('/users');
const user = await client.get('/users/123', { cache: true });
```

### client.post(path, data, options?)

Make a POST request.

```typescript
const newUser = await client.post('/users', { name: 'John' });
```

## Error Handling

All methods throw `ApiError` on failure:

```typescript
try {
  await client.get('/users');
} catch (error) {
  if (error instanceof ApiError) {
    console.log(error.statusCode, error.message);
  }
}
```

## Cross-References
- See: @.claude/skills/api-client/SKILL.md - Implementation patterns (+3K tokens)
- See: @../http-utils/CLAUDE.md - HTTP utilities
- **For complete schema**: See API-REFERENCE.md (+8K tokens)
```

### Key Elements

1. **Purpose statement** - "This file contains API reference only"
2. **Pointer to skill** - For operational/implementation knowledge
3. **Token cost warnings** - For linked deep documentation

---

## Pattern 3: Technical Implementation

**Purpose**: Feature-level documentation with implementation details.

**Location**: `/src/[feature]/CLAUDE.md` or `/features/[feature]/CLAUDE.md`

**Token Target**: <600 lines

### Complete Example

```markdown
> **Read When**: Working on authentication features or debugging auth issues
> **Last Updated**: 2025-12-30

# Authentication Module

**For operational knowledge, use skill:** @.claude/skills/auth-patterns/

## Architecture

Uses JWT with refresh token rotation. Tokens are stored in HttpOnly cookies.

```
User Request
    |
    v
[Auth Middleware] --> Token Valid? --> [Protected Route]
    |                      |
    No                    Yes
    |                      |
    v                      v
[Refresh Flow]       [Process Request]
```

## Key Files
- `middleware/auth.ts` - JWT verification and refresh logic
- `services/token.ts` - Token generation and rotation
- `routes/auth.ts` - Login/logout/refresh endpoints
- `models/session.ts` - Session storage schema

## Implementation Details

### Token Lifecycle
1. Login creates access token (15min) + refresh token (7 days)
2. Access token in memory, refresh token in HttpOnly cookie
3. On 401, client calls refresh endpoint
4. Refresh rotates both tokens (single-use refresh)

### Session Storage
Sessions stored in Redis with key pattern: `session:{userId}:{tokenId}`

## Security Constraints
- Never log tokens or passwords
- Refresh tokens must be single-use
- Rate limit login attempts (5/minute/IP)
- Invalidate all sessions on password change

## Known Issues
- [BUG-123] Race condition on concurrent refresh - Workaround: Use mutex in refresh endpoint
- [Fixed 2025-12-15] Token expiry timezone issue

## Testing
- Test location: `tests/auth/`
- Key scenarios: login, refresh, logout, concurrent refresh, session invalidation
- Coverage: 94%

## Cross-References
- See: @../users/CLAUDE.md - User management
- See: @../../.claude/skills/security/SKILL.md - Security patterns (+4K tokens)
- See: @../../docs/security/CLAUDE.md - Security architecture (+6K tokens)
```

### Key Elements

1. **Skill pointer** - "For operational knowledge, use skill"
2. **ASCII diagram** - Visual architecture
3. **Known issues** - Bugs and workarounds
4. **Cross-references** - With token costs

---

## Pattern 4: Auto-Loading Component

**Purpose**: Component-level documentation that auto-loads when working in that directory.

**Location**: `/sdk/src/[component]/CLAUDE.md`

**Token Target**: <400 lines

### Complete Example

```markdown
> **Auto-loaded**: When working in `sdk/src/core/` directory
> **Last Updated**: 2025-12-30

# Core SDK Components

This file auto-loads when Claude is working in the core directory.

## Component Overview

| File | Purpose | Key Exports |
|------|---------|-------------|
| `agent.ts` | Agent lifecycle management | `Agent`, `createAgent` |
| `context.ts` | Context system | `Context`, `ContextManager` |
| `tools.ts` | Tool registration | `Tool`, `registerTool` |
| `runtime.ts` | Execution runtime | `Runtime`, `executeAgent` |

## Quick Patterns

### Creating an Agent
```typescript
import { createAgent } from './agent';

const agent = createAgent({
  name: 'my-agent',
  tools: [searchTool, calculateTool],
  context: initialContext
});
```

### Registering a Tool
```typescript
import { registerTool } from './tools';

registerTool({
  name: 'search',
  description: 'Search the web',
  parameters: searchSchema,
  execute: async (params) => { /* ... */ }
});
```

## Key Invariants
- Agent name must be unique within a runtime
- Tools must be registered before agent creation
- Context is immutable; use `context.with()` for updates

## Dependencies
- `@project/types` - Shared type definitions
- `@project/utils` - Utility functions

## Cross-References
- See: @../context/CLAUDE.md - Context system details
- See: @../tools/CLAUDE.md - Tool system details
- See: @../../CLAUDE.md - SDK overview
- See: @../../../.claude/skills/sdk-development/SKILL.md - Development patterns (+3K tokens)
```

### Key Elements

1. **Auto-loaded header** - Different from "Read When"
2. **Component table** - Quick overview of files
3. **Quick patterns** - Copy-paste code
4. **Cross-references** - Relative paths using `@../`

---

## Cross-Reference Syntax Guide

### Basic Syntax

```markdown
See: @path/to/file.md - Brief description
```

### Path Types

| Path Type | Example | Use Case |
|-----------|---------|----------|
| Absolute from root | `@src/auth/CLAUDE.md` | Root-level references |
| Relative | `@../context/CLAUDE.md` | Within same package |
| Skill reference | `@.claude/skills/auth/SKILL.md` | Linking to skills |
| Code file | `@src/auth/middleware.ts` | Pointing to implementation |

### In Sections

```markdown
## Cross-References
- See: @Agent-Builder/CLAUDE.md - Overview of agent building
- See: @../context/CLAUDE.md - Context system details
- See: @sdk/src/core/CLAUDE.md - Core SDK components
- See: @.claude/skills/api-design/SKILL.md - REST API conventions

## Related Files
- @src/auth/middleware.ts - JWT verification implementation
- @config/auth.yml - Authentication configuration
- @tests/auth.test.ts - Authentication test suite
```

### In Tables

```markdown
| Your Task | Read First | Then Read |
|-----------|-----------|-----------|
| Adding agent | @Agent-Builder/CLAUDE.md | @sdk/src/core/CLAUDE.md |
| Database work | @src/db/CLAUDE.md | @docs/database/SCHEMA.md |
```

---

## Token Cost Patterns

### In Navigation Tables

```markdown
| Your Task | Read First | Then Read | Token Cost |
|-----------|-----------|-----------|------------|
| Quick fix | (stay here) | - | 0 |
| Feature work | @src/feature/CLAUDE.md | - | +2K |
| Deep dive | @references/COMPLETE.md | - | +10K |
```

### In Cross-References

```markdown
## Cross-References
- See: @.claude/skills/auth/ - Authentication (+3K tokens)
- See: @docs/architecture/CLAUDE.md - System design (+5K tokens)
```

### Inline Warnings

```markdown
**For complete schema**: See DATABASE.md (+8K tokens)

**Full API reference**: See API-DOCS.md (+15K tokens)
```

### Token Estimation Guidelines

| Content Type | Typical Size | Token Estimate |
|--------------|--------------|----------------|
| Simple CLAUDE.md | 100-200 lines | 500-1K tokens |
| Detailed CLAUDE.md | 200-400 lines | 1-3K tokens |
| SKILL.md | 300-500 lines | 2-4K tokens |
| Reference file | 500-2000 lines | 5-15K tokens |
| Complete API docs | 2000+ lines | 10-30K tokens |

---

## Anti-Patterns to Avoid

### Missing Header
```markdown
# Authentication Module

## Purpose
...
```
**Problem**: No "Read When" header makes it unclear when to read.

**Fix**: Always start with the header block.

### No Token Costs
```markdown
## Cross-References
- See DATABASE.md for schema
- See API-DOCS.md for API reference
```
**Problem**: Developers don't know the cost of following links.

**Fix**: Add token costs to help developers make informed decisions.

### Wrong Purpose Type
```markdown
# packages/api-client/CLAUDE.md

## How to Implement Features
[Detailed implementation guide...]
```
**Problem**: Implementation details in an API reference file.

**Fix**: Use "This file contains API reference only" and link to a skill for implementation.

### Missing Cross-References
```markdown
# Authentication Module

## Architecture
Uses JWT tokens.
[No links to related files]
```
**Problem**: No way to navigate to related documentation.

**Fix**: Always include cross-references section with `@filename` syntax.
