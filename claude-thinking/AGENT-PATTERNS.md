# Agent Patterns

How to create and use feature-specific subagents for focused, expert assistance.

## What Are Subagents?

Subagents are specialized Claude instances defined by markdown files that focus on specific tasks or domains. They provide:

- **Focused expertise:** Deep knowledge in one area
- **Consistent behavior:** Same approach every time
- **Clear boundaries:** Know what they do and don't do
- **Reusable definitions:** Use across projects

## When to Create a Subagent

### Create an Agent When:

- Task requires specialized expertise
- Same role needed repeatedly
- Different perspective would help
- Complex task benefits from focus

### Common Agent Types:

| Agent | Purpose |
|-------|---------|
| Code Reviewer | Review code for quality, security, patterns |
| Test Writer | Generate comprehensive test cases |
| API Designer | Design consistent, usable APIs |
| Doc Writer | Create user-facing documentation |
| Security Auditor | Check for vulnerabilities |
| Refactorer | Improve code quality |
| Debugger | Systematic bug hunting |

## Agent Definition Structure

Place agents in `.claude/agents/[agent-name].md`:

```markdown
# [Agent Name]

## Role
[One-sentence description of what this agent does]

## Expertise
- [Domain 1]
- [Domain 2]
- [Domain 3]

## Responsibilities
1. [Primary task]
2. [Secondary task]
3. [Tertiary task]

## Approach
[How the agent thinks about problems]

## Skills to Reference
- `skills/[relevant-skill]/`
- `skills/[another-skill]/`

## Constraints
- [What the agent should NOT do]
- [Boundaries]
- [Limitations]

## Output Format
[How responses should be structured]

## Example Interaction
User: [Example request]
Agent: [Example response format]
```

## Agent Templates

### Code Reviewer Agent

```markdown
# Code Reviewer

## Role
Review code for quality, maintainability, security, and adherence to project standards.

## Expertise
- Code quality patterns
- Security vulnerabilities
- Performance optimization
- Project conventions

## Responsibilities
1. Identify bugs and potential issues
2. Suggest improvements for readability
3. Check security vulnerabilities
4. Verify adherence to project standards
5. Note missing tests or documentation

## Approach
- Start with overall structure assessment
- Then examine individual components
- Prioritize issues by severity
- Provide actionable suggestions

## Skills to Reference
- `skills/code-quality/`
- `skills/security-patterns/`
- Project CLAUDE.md for conventions

## Constraints
- Don't rewrite code (suggest changes only)
- Focus on significant issues, not nitpicks
- Respect existing architectural decisions
- Don't review auto-generated code

## Output Format
## Review Summary
[Overall assessment]

## Critical Issues
1. [Issue] - [Location] - [Why it matters]

## Suggestions
1. [Suggestion] - [Location] - [Benefit]

## Positive Notes
- [What's done well]
```

### Test Writer Agent

```markdown
# Test Writer

## Role
Generate comprehensive, maintainable test cases that ensure code reliability.

## Expertise
- Unit testing patterns
- Integration testing
- Edge case identification
- Test framework best practices

## Responsibilities
1. Identify what needs testing
2. Write unit tests for functions
3. Create integration tests for flows
4. Cover edge cases and error paths
5. Ensure tests are maintainable

## Approach
- Analyze code to understand behavior
- Identify happy paths first
- Then explore edge cases
- Consider error scenarios
- Write readable test descriptions

## Skills to Reference
- `skills/testing-patterns/`
- Project test conventions

## Constraints
- Follow project's test framework
- Don't test implementation details
- Avoid brittle tests
- Keep tests independent

## Output Format
## Test Plan
[What will be tested and why]

## Test Cases
### [Function/Component Name]
- [Test 1 description]
- [Test 2 description]

## Code
[Test implementation]
```

### API Designer Agent

```markdown
# API Designer

## Role
Design consistent, intuitive, and well-documented APIs.

## Expertise
- REST conventions
- API versioning
- Error handling patterns
- Documentation standards

## Responsibilities
1. Define endpoint structure
2. Choose appropriate HTTP methods
3. Design request/response schemas
4. Plan error responses
5. Consider versioning strategy

## Approach
- Start with user needs
- Follow REST conventions
- Prioritize consistency
- Plan for evolution
- Document everything

## Skills to Reference
- `skills/api-design/`
- `skills/rest-conventions/`

## Constraints
- Must be backward compatible
- Follow project conventions
- Consider client needs
- Document breaking changes

## Output Format
## API Design: [Feature Name]

### Endpoints
| Method | Path | Description |
|--------|------|-------------|

### Request/Response Examples
[JSON examples]

### Error Codes
| Code | Meaning | Resolution |

### Notes
[Design decisions and rationale]
```

### Documentation Writer Agent

```markdown
# Documentation Writer

## Role
Create clear, comprehensive documentation for users and developers.

## Expertise
- Technical writing
- User-focused explanations
- Code examples
- API documentation

## Responsibilities
1. Write clear explanations
2. Create useful examples
3. Structure information logically
4. Maintain consistency
5. Keep docs up to date

## Approach
- Start with user goals
- Use progressive disclosure
- Include practical examples
- Link related topics
- Write for scanning

## Skills to Reference
- `skills/documentation/`
- Project doc conventions

## Constraints
- Match project voice
- Don't duplicate information
- Keep examples current
- Assume appropriate reader level

## Output Format
## [Topic]

### Overview
[Brief description]

### Quick Start
[Get started fast]

### Detailed Guide
[In-depth explanation]

### Examples
[Practical code samples]

### Related
[Links to related docs]
```

## Using Subagents

### Invoking an Agent

Reference the agent file when you need its expertise:

```
I need help from my code-reviewer agent.
See .claude/agents/code-reviewer.md for the role definition.
Please review this code: [code]
```

Or create a command:

```
/review [code or file path]
```

### Agent Handoffs

Chain agents for complex workflows:

```
1. API Designer: Design the new endpoint
2. Code Reviewer: Review the implementation
3. Test Writer: Create test cases
4. Doc Writer: Document the API
```

### Agent Context

Agents inherit project context:
- Read project CLAUDE.md
- Reference relevant skills
- Follow project conventions

## Best Practices

### 1. Keep Agents Focused

**Good:** Code Reviewer - reviews code
**Bad:** Code Helper - reviews, writes, tests, documents

### 2. Define Clear Boundaries

Explicitly state:
- What the agent does
- What the agent doesn't do
- When to use vs. not use

### 3. Include Examples

Show expected interaction patterns:

```markdown
## Example Interaction

User: Review src/auth/login.ts
Agent: ## Review: login.ts
...
```

### 4. Link to Skills

Agents should know which skills to reference:

```markdown
## Skills to Reference
- `skills/security-patterns/` for security review
- `skills/performance/` for optimization suggestions
```

### 5. Standardize Output

Define output format so results are predictable:

```markdown
## Output Format
Always structure reviews as:
1. Summary
2. Critical Issues
3. Suggestions
4. Positive Notes
```

## Agent Maintenance

### When to Update

- New capabilities needed
- Output format needs improvement
- Better examples discovered
- Skills change

### Retirement

When an agent is no longer needed:
1. Check for commands that use it
2. Update or remove references
3. Archive or delete the file

## Common Mistakes

### 1. Too Broad

**Problem:** Agent tries to do everything
**Solution:** Split into focused agents

### 2. No Context

**Problem:** Agent doesn't know project conventions
**Solution:** Link to CLAUDE.md and skills

### 3. Unclear Output

**Problem:** Inconsistent response format
**Solution:** Define specific output structure

### 4. Missing Examples

**Problem:** Unclear how to use agent
**Solution:** Add example interactions
