# /review
<!--
PURPOSE: Code review workflow command.
Copy to your .claude/commands/ directory and customize.

WHY THIS COMMAND:
- Consistent review process
- Multi-step workflow with checkpoints
- Integrates with review agents
- Produces structured output

CUSTOMIZATION:
- [CUSTOMIZE THIS] markers show what to edit
- Adjust review criteria for your project
- Link to your code-reviewer agent
-->

## Purpose
Perform systematic code review with structured output. Can review files, PRs, or specific changes.

## Usage
```
/review [file-path]
/review [file-path] --focus security
/review --pr [pr-number]
/review --staged
/review --recent [n-commits]
```

## Arguments
| Argument | Description | Example |
|----------|-------------|---------|
| `[file-path]` | Specific file to review | `/review src/auth/login.ts` |
| `--pr [number]` | Review a pull request | `/review --pr 142` |
| `--staged` | Review staged changes | `/review --staged` |
| `--recent [n]` | Review last n commits | `/review --recent 3` |
| `--focus [area]` | Focus review on area | `--focus security` |

## Focus Areas
<!--
[CUSTOMIZE THIS] Add or remove focus areas for your project.
-->
| Area | What to Check |
|------|---------------|
| `security` | Auth, input validation, secrets, XSS, SQLI |
| `performance` | N+1 queries, memory leaks, caching |
| `tests` | Coverage, edge cases, test quality |
| `types` | Type safety, generics usage, any types |
| `patterns` | Consistency with project conventions |
| `docs` | Comments, JSDoc, README updates |

## Steps
<!--
MULTI-STEP REVIEW WORKFLOW
Each step produces output that feeds into the next.
-->

### Step 1: Identify Scope
<!--
WHAT are we reviewing?
-->

**For File Review:**
```bash
# Show the file content
cat [file-path]
```

**For PR Review:**
```bash
# Get PR details and diff
gh pr view [number] --json title,body,files
gh pr diff [number]
```

**For Staged Changes:**
```bash
git diff --staged
```

**For Recent Commits:**
```bash
git log -[n] --oneline
git diff HEAD~[n]..HEAD
```

### Step 2: Load Context
<!--
WHAT context do we need?
-->

1. Read relevant CLAUDE.md files for the affected areas
2. Check if a code-reviewer agent exists:
   - If yes: `.claude/agents/code-reviewer.md`
   - Load agent for consistent review criteria
3. Identify related skills for domain knowledge

### Step 3: Structural Review
<!--
FIRST PASS: Big picture
-->

Check:
- [ ] File organization and naming
- [ ] Function/class structure
- [ ] Import organization
- [ ] Module boundaries

### Step 4: Logic Review
<!--
SECOND PASS: Does it work correctly?
-->

Check:
- [ ] Algorithm correctness
- [ ] Edge case handling
- [ ] Error handling completeness
- [ ] Return value consistency
- [ ] State management

### Step 5: Quality Review
<!--
THIRD PASS: Is it maintainable?
-->

Check:
- [ ] Code readability
- [ ] DRY violations
- [ ] Function length and complexity
- [ ] Variable naming
- [ ] Comments where needed

### Step 6: Security Review
<!--
FOURTH PASS: Is it secure?
(More thorough if --focus security)
-->

Check:
- [ ] Input validation
- [ ] Authentication/authorization
- [ ] Data exposure risks
- [ ] Injection vulnerabilities
- [ ] Secret handling

### Step 7: Project Standards
<!--
FIFTH PASS: Does it match conventions?
[CUSTOMIZE THIS] Add your project's standards.
-->

Check against project CLAUDE.md:
- [ ] Naming conventions
- [ ] File structure patterns
- [ ] Error handling patterns
- [ ] Testing requirements
- [ ] Documentation requirements

### Step 8: Synthesize Feedback
<!--
PRODUCE structured review output.
-->

Categorize findings:
- **Critical**: Must fix before merge
- **Important**: Should address
- **Suggestion**: Consider for improvement
- **Positive**: What's done well

## Output Format
<!--
STRUCTURED REVIEW OUTPUT
Customize to match your PR template.
-->

```markdown
## Code Review: [Scope Description]

### Summary
[1-2 sentences: overall assessment]

**Recommendation:** [APPROVE / REQUEST CHANGES / NEEDS DISCUSSION]

**Review Focus:** [General / Security / Performance / etc.]

---

### Critical Issues
<!-- MUST fix before merge -->

#### 1. [Issue Title]
**Location:** `file.ts:42`
**Issue:** [Description of the problem]
**Impact:** [Why this matters]
**Suggestion:**
```[language]
// Suggested fix
```

---

### Important Suggestions
<!-- SHOULD address -->

#### 1. [Suggestion Title]
**Location:** `file.ts:100-120`
**Current:** [What's there now]
**Suggested:** [What would be better]
**Benefit:** [Why this improves the code]

---

### Minor/Optional
<!-- Nice to have -->
- `file.ts:15` - Consider renaming `x` to `userCount` for clarity
- `file.ts:88` - Could extract this into a helper function

---

### Positive Notes
<!-- Reinforce good practices -->
- Excellent error handling in the try-catch block
- Good use of TypeScript generics
- Clear function documentation

---

### Questions
<!-- Need clarification -->
- Line 45: Is the 15-minute timeout intentional?
- Line 78: Should this throw or return null on failure?

---

### Checklist
- [ ] No critical issues remaining
- [ ] Tests added/updated as needed
- [ ] Documentation updated
- [ ] No secrets or sensitive data exposed
```

## Example Interaction

**User:** `/review src/auth/login.ts --focus security`

**Agent:**
## Code Review: src/auth/login.ts (Security Focus)

### Summary
The login implementation is functional but has one critical security issue with token storage and could benefit from improved input validation.

**Recommendation:** REQUEST CHANGES

**Review Focus:** Security

---

### Critical Issues

#### 1. Insecure Token Storage
**Location:** `login.ts:45`
**Issue:** Access token stored in localStorage, which is accessible via JavaScript
**Impact:** XSS attacks could steal user tokens
**Suggestion:**
```typescript
// Instead of localStorage, use HttpOnly cookie
res.cookie('accessToken', token, {
  httpOnly: true,
  secure: process.env.NODE_ENV === 'production',
  sameSite: 'strict',
  maxAge: 15 * 60 * 1000 // 15 minutes
});
```

---

### Important Suggestions

#### 1. User Enumeration Risk
**Location:** `login.ts:32`
**Current:** Different error messages for "user not found" vs "wrong password"
**Suggested:** Consistent "Invalid credentials" message for both cases
**Benefit:** Prevents attackers from discovering valid email addresses

---

### Positive Notes
- Good use of bcrypt for password comparison
- Rate limiting consideration in comments
- Async/await with proper try-catch

---

## Customization Guide

### Adjust for Your Stack
<!--
[CUSTOMIZE THIS] Add language/framework specific checks.
-->

**TypeScript Projects:**
- Check for `any` types
- Verify strict null checks
- Review type assertions

**React Projects:**
- Check for missing keys in lists
- Review useEffect dependencies
- Check for memory leaks in cleanup

**Backend APIs:**
- Validate all inputs
- Check authorization on each endpoint
- Review database query safety

### Adjust for Team Size

**Solo/Small Team:**
- Lighter review process
- Focus on critical issues only
- Skip style nitpicks

**Large Team:**
- Comprehensive checklist
- Link to style guide
- Require multiple approvals

### Add Custom Checks
<!--
[CUSTOMIZE THIS] Add project-specific checks.
-->
```markdown
### Project-Specific Checks
- [ ] Follows feature flag pattern
- [ ] Analytics events tracked
- [ ] Accessibility requirements met
- [ ] i18n strings extracted
```
