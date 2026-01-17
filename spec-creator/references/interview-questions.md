# Interview Questions Reference

Complete question bank organized by phase. Each question includes recommendation patterns.

---

## Phase 1: Vision & Problem

### Q1.1: Problem Definition
**Question**: "What problem does your project solve?"

**How to ask**: Use open-ended format first, then help refine.

**Follow-up probes**:
- "Can you give a specific example of someone experiencing this?"
- "How urgent is this problem for users?"
- "Is this a 'nice to have' or a 'must have' solution?"

**Red flags**:
- Vague problems ("make things better")
- Solutions looking for problems
- Multiple unrelated problems

---

### Q1.2: Problem Impact
**Question**: "What happens if this problem isn't solved?"

**Why this matters**: Establishes urgency and validates the need.

**Good answers**:
- Specific consequences (time lost, money wasted, frustration)
- Quantifiable impact when possible

**Weak answers**:
- "Nothing really changes" → Reconsider if problem is real
- "Users are mildly annoyed" → May not justify building

---

### Q1.3: Current Solutions
**Question**: "Are there existing solutions? What's missing from them?"

**Recommendation**: If user doesn't know, offer to search together.

**Categories to identify**:
- Direct competitors (same problem, same approach)
- Indirect competitors (same problem, different approach)
- Workarounds (how people cope today)

**Key insight needed**: What's the gap that justifies a new solution?

---

### Q1.4: Transformation
**Question**: "What's the transformation for users? (Before → After)"

**Template to fill**:
```
Before: [Current painful state]
After: [Desired improved state]
```

**Example**:
- Before: "Spending 2 hours manually tracking expenses in spreadsheets"
- After: "Automatically categorized expenses with 5-minute weekly review"

---

## Phase 2: Target Audience

### Q2.1: Primary Persona
**Question**: "Describe your ideal user in detail"

**Details to gather**:
| Attribute | Example |
|-----------|---------|
| Age range | 25-40 |
| Occupation | Freelance designers |
| Tech comfort | Moderate (uses Figma, Notion) |
| Goals | Save time on admin work |
| Frustrations | Invoicing takes too long |

**Recommendation**: Focus on ONE primary persona first. Secondary personas come later.

---

### Q2.2: Technical Level
**Question**: "What's their technical skill level?"

**Options with implications**:

| Level | Description | UX Implication |
|-------|-------------|----------------|
| Non-technical | Avoids anything "techy" | Needs maximum hand-holding, no jargon |
| Tech-comfortable | Uses apps daily, tries new tools | Standard modern UX works |
| Technical | Developers, power users | Can handle complexity, wants efficiency |

**Recommendation**: When in doubt, design for one level below your guess.

---

### Q2.3: Device Usage
**Question**: "What devices do they primarily use?"

**Options**:
- **Mobile-first** (Recommended if consumer app or on-the-go usage)
- **Desktop-first** (Recommended if B2B dashboard or complex workflows)
- **Both equally** (Most expensive to build well)

**Why this matters**: Determines responsive strategy and interaction patterns.

---

### Q2.4: Budget/Willingness to Pay
**Question**: "What's their budget or willingness to pay?"

**Options with business implications**:

| Model | Best For | Pricing Psychology |
|-------|----------|-------------------|
| Free (ad-supported) | Mass consumer, content | Need millions of users |
| Freemium | Building audience, virality | Free gets users, paid gets power users |
| Paid from day one | B2B, professional tools | Filters to serious users |
| Enterprise | Large organizations | High touch, custom pricing |

**Recommendation**: Start with clear value before monetizing.

---

## Phase 3: Core Features

### Q3.1: Core Value
**Question**: "What's the ONE thing users must be able to do?"

**Why only one**: Forces clarity on the core value proposition.

**Examples**:
- Notion → "Create and organize documents"
- Stripe → "Accept payments"
- Calendly → "Schedule meetings without back-and-forth"

**If user struggles**: Ask "If your app could only do ONE thing, what would it be?"

---

### Q3.2: MVP Features
**Question**: "What 3-5 features are absolutely required for launch?"

**Framework for prioritization**:

| Feature | Impact | Effort | Include in MVP? |
|---------|--------|--------|-----------------|
| [Feature] | High/Med/Low | High/Med/Low | Yes/No/Maybe |

**Recommendation**:
- High Impact + Low Effort = Always include
- High Impact + High Effort = Include if core to value
- Low Impact + Any Effort = Defer to Phase 2

**Warning signs of scope creep**:
- More than 7 MVP features
- Features that don't connect to core value
- "Would be cool to have..."

---

### Q3.3: Scope Boundaries
**Question**: "What should this NOT do?"

**Why this matters**: Prevents scope creep and clarifies positioning.

**Examples**:
- "This is NOT a social network (no profiles, no following)"
- "This does NOT replace [competitor] for [use case]"
- "This is NOT for enterprise (no SSO, no audit logs in v1)"

---

### Q3.4: Phase 2 Features
**Question**: "What features are nice-to-have for v2?"

**Purpose**: Park good ideas without committing to them.

**Categories**:
- Enhancements to MVP features
- New capabilities
- Integrations
- Admin/analytics tools

---

## Phase 4: Design & UX

### Q4.1: Visual Inspiration
**Question**: "Share screenshots from sites with designs you like"

**Follow-up for each screenshot**:
- "What specifically do you like about this?"
- "Is it the colors, layout, typography, or interactions?"
- "How would you adapt this for your project?"

**Categories for organization**:
- `layout/` - Page structure, grids, spacing
- `colors/` - Color palettes, gradients, contrasts
- `typography/` - Fonts, hierarchies, text treatments
- `interactions/` - Buttons, forms, animations, hover states

---

### Q4.2: Brand Personality
**Question**: "Describe the feeling you want users to have"

**Options with design implications**:

| Personality | Colors | Typography | Spacing |
|-------------|--------|------------|---------|
| Professional | Blues, grays | Sans-serif, clean | Generous |
| Playful | Bright, varied | Rounded, friendly | Dynamic |
| Minimal | Monochrome | Simple, elegant | Lots of white |
| Bold | High contrast | Strong, impactful | Dramatic |
| Warm | Earth tones | Soft, approachable | Comfortable |
| Technical | Dark mode | Monospace accents | Dense |

---

### Q4.3: Responsive Strategy
**Question**: "Mobile-first or desktop-first?"

**Recommendation by project type**:
- Consumer app → Mobile-first
- B2B SaaS → Desktop-first
- Content site → Mobile-first
- Complex dashboard → Desktop-first, mobile as companion

---

### Q4.4: Accessibility
**Question**: "Any accessibility requirements?"

**Recommendation**: Always aim for WCAG 2.1 AA minimum.

**Key considerations**:
- Color contrast (4.5:1 for normal text)
- Keyboard navigation
- Screen reader compatibility
- Focus indicators

---

## Phase 5: Technical Architecture

### Q5.1: Stack Constraints
**Question**: "Any tech stack preferences or constraints?"

**Common constraints**:
- Team familiarity ("we only know Python")
- Hosting requirements ("must be on AWS")
- Compliance ("HIPAA, GDPR, SOC2")
- Budget ("must use free tiers")

---

### Q5.2: Scale Expectations
**Question**: "Expected user volume?"

**Tiers with infrastructure implications**:

| Scale | Users | Database | Hosting |
|-------|-------|----------|---------|
| Small | <1,000 | SQLite/Free tier | Vercel free |
| Medium | 1K-100K | Supabase Pro | Vercel Pro |
| Large | 100K-1M | Managed Postgres | Dedicated |
| Massive | 1M+ | Distributed | Custom |

**Recommendation**: Start small, design for medium, plan for large.

---

### Q5.3: Real-time Features
**Question**: "Real-time features needed?"

**Examples**:
- Live updates (Supabase Realtime, Convex)
- Chat/messaging (Ably, Pusher)
- Collaboration (Liveblocks, Yjs)

**Cost implication**: Real-time adds complexity and cost.

---

### Q5.4: Integrations
**Question**: "Third-party integrations required?"

**Common categories**:
| Category | Options |
|----------|---------|
| Payments | Stripe, Lemon Squeezy, Paddle |
| Email | Resend, SendGrid, Postmark |
| Auth | Clerk, Auth0, Supabase Auth |
| Analytics | PostHog, Mixpanel, Plausible |
| Storage | Cloudflare R2, AWS S3, Supabase Storage |

---

## Phase 6: Business & Operations

### Q6.1: Pricing Model
**Question**: "Free, freemium, or paid from day one?"

**Decision framework**:

| Model | When to Use | Pros | Cons |
|-------|-------------|------|------|
| Free | Building audience | Low barrier | Need other revenue |
| Freemium | Product-led growth | Wide funnel | Free users cost money |
| Paid | B2B, clear value | Revenue from day 1 | Smaller user base |

---

### Q6.2: Maintenance
**Question**: "Who maintains this after launch?"

**Options**:
- Solo founder (everything yourself)
- Small team (distributed responsibilities)
- Outsourced (developers on contract)

**Things to maintain**:
- Bug fixes
- Security updates
- Feature requests
- Customer support
- Infrastructure

---

### Q6.3: Success Metrics
**Question**: "What metrics define success?"

**Common metrics by type**:

| Type | Metrics |
|------|---------|
| Acquisition | Signups, Traffic, CAC |
| Activation | Onboarding completion, First value |
| Retention | DAU/MAU, Churn rate |
| Revenue | MRR, LTV, Conversion rate |
| Engagement | Session duration, Actions per session |

**Recommendation**: Pick 3-5 key metrics. More is confusing.
