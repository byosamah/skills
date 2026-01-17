# SPEC.md Sections Guide

What each section of the SPEC.md should contain and why it matters.

---

## 1. Executive Summary

**What it is**: 2-3 sentences that capture the essence of the entire project.

**Purpose**: Anyone should understand what you're building after reading this.

**Template**:
```
[Project Name] is a [type of product] that helps [target audience] to [core value proposition].
It solves [key problem] by [key approach/differentiator].
```

**Example**:
> InvoiceFlow is a SaaS tool that helps freelance designers send professional invoices in under 60 seconds. It solves the frustration of time-consuming invoicing by auto-filling client details and providing beautiful templates.

**Red flags**:
- More than 4 sentences
- Jargon-heavy
- Doesn't mention the user or problem

---

## 2. Problem Statement

### The Problem
**What to include**:
- Specific pain point (not vague)
- Who experiences it
- How often
- Current workarounds

**Example**:
> Freelance designers spend 2-3 hours per week on invoicing tasks. They switch between spreadsheets, email, and payment processors. Many forget to follow up on overdue invoices, losing an estimated 5-10% of revenue.

### Who Experiences This
**What to include**:
- Primary affected group
- Size of the problem (how many people)
- Their current emotional state

### Current Solutions & Gaps
**What to include**:
- Direct competitors (name them)
- What they do well
- What's missing or broken
- Why you can do better

---

## 3. Solution Overview

**What it is**: How your project specifically solves the problem.

**Template**:
```
[Project Name] solves this by:
1. [Key capability 1]
2. [Key capability 2]
3. [Key capability 3]
```

**Keep it to 3-5 bullet points maximum.**

---

## 4. Target Audience

### Primary Persona
**Required fields**:

| Field | Description |
|-------|-------------|
| Name | Give them a real name (e.g., "Sarah the Freelancer") |
| Demographics | Age, location, occupation |
| Technical Level | Non-technical / Comfortable / Technical |
| Goals | What they want to achieve |
| Pain Points | Current frustrations |
| Devices | Mobile, desktop, or both |
| Budget | Willingness to pay |

### Secondary Personas (Optional)
List additional user types with brief descriptions.

**Example**:
> **Secondary**: Agency owners who manage multiple freelancers' invoicing.

---

## 5. Feature Specification

### MVP (Must Have)
Use a prioritized table:

| Priority | Feature | Description | Success Metric |
|----------|---------|-------------|----------------|
| P0 | Invoice creation | Create and send invoices | < 60 seconds |
| P0 | Client management | Store client details | Auto-fill works |
| P1 | Payment tracking | Mark invoices as paid | 100% accuracy |

**Priority levels**:
- P0 = Launch blocker (must have)
- P1 = Important but can ship without
- P2 = Nice to have

### Phase 2 (Nice to Have)
Same format, but clearly marked as post-launch.

### Out of Scope
Explicitly list what you're NOT building:
- No accounting features (use QuickBooks integration)
- No team collaboration (solo freelancers only)
- No mobile app (web-only for v1)

---

## 6. Design References

### How to Structure

```markdown
### Layout Inspiration
![Site Name - What I Like](./screenshots/layout/site-name.png)
- What appeals: Grid system, whitespace usage
- How to adapt: Use similar card layout for invoice list

### Color Inspiration
![Site Name - Palette](./screenshots/colors/site-name.png)
- Colors to extract: Primary blue (#3B82F6), soft gray (#F3F4F6)
- Mood: Professional but approachable

### Typography Inspiration
![Site Name - Text](./screenshots/typography/site-name.png)
- Font choices: Sans-serif headers, readable body
- Hierarchy: Clear H1 > H2 > body distinction

### Interaction Inspiration
![Site Name - UI](./screenshots/interactions/site-name.png)
- Specific element: Button hover states, form validation
- Why it works: Immediate feedback, clear affordances
```

---

## 7. Technical Architecture

### Stack Overview
| Layer | Technology | Why This Choice |
|-------|------------|-----------------|
| Frontend | Next.js 14 | Server components, great DX |
| Styling | Tailwind + shadcn/ui | Rapid development |
| Backend | Supabase | All-in-one, cost-effective |
| Auth | Supabase Auth | Included, secure |
| Payments | Stripe | Industry standard |
| Hosting | Vercel | Zero-config deploys |

### Estimated Monthly Costs
| Service | Tier | Cost |
|---------|------|------|
| Supabase | Pro | $25 |
| Vercel | Pro | $20 |
| Stripe | Usage | ~$3 per $100 |
| **Total** | | ~$50 + transaction fees |

---

## 8. Database Schema

**Format**: Entity descriptions with relationships.

**Example**:
```
### Entities

**Users**
- id (uuid, primary key)
- email (string, unique)
- name (string)
- created_at (timestamp)

**Clients**
- id (uuid, primary key)
- user_id (foreign key → Users)
- name (string)
- email (string)
- company (string, optional)

**Invoices**
- id (uuid, primary key)
- user_id (foreign key → Users)
- client_id (foreign key → Clients)
- amount (decimal)
- status (enum: draft, sent, paid, overdue)
- due_date (date)
- sent_at (timestamp, optional)
- paid_at (timestamp, optional)

### Relationships
- User has many Clients
- User has many Invoices
- Client has many Invoices
```

---

## 9. Authentication Flow

**What to document**:
1. Sign up process
2. Sign in options (email, social, magic link)
3. Password reset flow
4. Session management
5. Account deletion

**Example**:
```
### Sign Up
1. User enters email
2. Magic link sent to email
3. User clicks link, account created
4. Redirect to onboarding

### Sign In
- Magic link (default)
- Google OAuth (optional)
- No passwords stored

### Session
- JWT tokens stored in httpOnly cookies
- 7-day expiry, refresh on activity
```

---

## 10. Deployment Strategy

**What to include**:
- Hosting platform
- CI/CD approach
- Environment setup (dev, staging, prod)
- Domain/DNS

**Example**:
```
### Hosting
- Frontend: Vercel (auto-deploy from main branch)
- Database: Supabase (managed Postgres)

### Environments
- Development: Local + Supabase branch
- Staging: Vercel preview deployments
- Production: invoiceflow.com

### CI/CD
- Push to main → Auto deploy to production
- Pull request → Preview deployment
- Tests run on every commit
```

---

## 11. Pricing Model

**What to include**:
- Tier structure
- Feature differences
- Price points
- Billing frequency

**Example**:
```
### Tiers

| Tier | Price | Features |
|------|-------|----------|
| Free | $0 | 5 invoices/month, basic templates |
| Pro | $12/mo | Unlimited invoices, all templates, reminders |
| Business | $29/mo | + Team accounts, API access, priority support |

### Billing
- Monthly or annual (20% discount for annual)
- 14-day free trial of Pro
- No credit card required for free tier
```

---

## 12. Success Metrics

| Metric | Target (3 months) | How Measured |
|--------|-------------------|--------------|
| Signups | 500 users | Supabase auth count |
| Activation | 60% send first invoice | Custom event tracking |
| Retention | 40% weekly active | PostHog DAU/WAU |
| Revenue | $1,000 MRR | Stripe dashboard |
| NPS | 40+ | Quarterly survey |

---

## 13. Timeline Estimate

| Phase | Duration | Deliverables |
|-------|----------|--------------|
| Foundation | 2 weeks | Auth, database, basic UI |
| Core Features | 3 weeks | Invoice creation, client management |
| Polish | 1 week | Edge cases, mobile responsive |
| Beta Launch | 1 week | Deploy, 10 beta users |
| Iterate | 2 weeks | Feedback incorporation |
| Public Launch | - | Marketing, Product Hunt |

**Total**: ~9 weeks to public launch

---

## 14. Open Questions

Use checkboxes for tracking:

- [ ] Should we support multiple currencies in v1?
- [ ] Integration with QuickBooks or standalone only?
- [ ] How to handle invoice disputes?
- [ ] White-label option for agencies?

**Purpose**: Document decisions that need to be made later, so nothing gets forgotten.
