---
name: spec-creator
description: |
  Create comprehensive SPEC.md files for project ideas through intelligent interviewing.
  Use when: (1) Starting a new project, (2) Documenting project requirements,
  (3) Planning before implementation, (4) Collecting design inspiration,
  (5) User says "I have an idea" or describes a project concept
context: fork
model: opus
effort: high
---

# Spec Creator Skill

Create comprehensive project specifications through guided discovery. This skill interviews users about their project idea and generates a complete SPEC.md file with all decisions documented.

## Trigger

Activate when:
- User runs `/spec`
- User says "I have an idea for..." or "I want to build..."
- User asks to document project requirements
- User wants to plan before coding

## Core Workflow

### Step 0: Setup

Before starting the interview:

1. **Ask for project folder path** using AskUserQuestion:
   - "Where should I save this project's SPEC.md and design references?"
   - Recommend: `~/Projects/<project-name>/`

2. **Create folder structure**:
   ```
   project-folder/
   ├── SPEC.md
   └── screenshots/
       ├── layout/
       ├── colors/
       ├── typography/
       └── interactions/
   ```

3. **Get project name** for the folder and SPEC.md title

---

## Interview Protocol

### How to Ask Questions

**CRITICAL**: Every question MUST include:
1. **A recommended answer** with reasoning (helps non-technical users)
2. **Alternative options** with trade-offs explained
3. **"Why this matters"** - educational context

Use AskUserQuestion with batched questions (3-4 per phase).

Example format:
```
Question: "What type of project is this?"

Option A: SaaS Web App (Recommended for recurring revenue)
- Best for: Subscription-based tools, dashboards, user accounts
- Why recommended: Scalable business model, proven patterns

Option B: Marketing Website
- Best for: Showcasing products/services, lead generation
- Trade-off: Simpler but no recurring revenue

Option C: Mobile App
- Best for: On-the-go access, push notifications, offline use
- Trade-off: App store approval, higher development cost
```

---

## Phase 1: Vision & Problem (The "Why")

**Goal**: Understand why this project needs to exist.

Ask these questions (batch 3-4 at a time):

1. **Problem Definition**
   - "What problem does your project solve?"
   - "Who currently experiences this problem?"
   - "What happens if this problem isn't solved?"

2. **Competitive Landscape**
   - "Are there existing solutions? What's missing from them?"
   - Recommend: Do a quick search together to understand the market

3. **Transformation**
   - "What's the transformation for users? (Before → After)"

**Output for SPEC.md**:
- Problem Statement section
- Competitive Analysis notes
- Value Proposition

---

## Phase 2: Target Audience (The "Who")

**Goal**: Define exactly who this is for.

Ask these questions:

1. **Primary Persona**
   - "Describe your ideal user in detail (age, job, tech level)"
   - "What's their biggest frustration with current solutions?"

2. **Usage Context**
   - "What devices do they primarily use? (mobile/desktop/both)"
   - Recommend: If unsure, go mobile-first (60%+ of web traffic)

3. **Willingness to Pay**
   - "What's their budget/willingness to pay?"
   - Options: Free (ad-supported), Freemium, Paid, Enterprise

**Output for SPEC.md**:
- Target Audience section with persona details
- Device priority decision
- Pricing tier insight

---

## Phase 3: Core Features (The "What")

**Goal**: Define MVP scope clearly.

Ask these questions:

1. **Core Value**
   - "What's the ONE thing users must be able to do?"
   - This becomes the #1 MVP feature

2. **MVP Features**
   - "What 3-5 features are absolutely required for launch?"
   - Recommend: Fewer is better. Ship, learn, iterate.

3. **Scope Boundaries**
   - "What should this NOT do? (explicit boundaries)"
   - Helps prevent scope creep

4. **Phase 2 Features**
   - "What features are nice-to-have for v2?"
   - Park these for later

**Output for SPEC.md**:
- Feature Specification (MVP table)
- Phase 2 features list
- Scope boundaries

---

## Phase 4: Design & UX (The "Look & Feel")

**Goal**: Collect visual inspiration and define interaction patterns.

Ask these questions:

1. **Visual Inspiration**
   - "Share screenshots from sites with designs you like"
   - "What specifically do you like about each? (colors, layout, typography)"

   When user provides screenshots:
   - Run `organize_references.py` to copy to project folder
   - Ask which category: layout, colors, typography, or interactions

2. **Brand Personality**
   - "Describe the feeling you want users to have"
   - Options: Professional, Playful, Minimal, Bold, Warm, Technical

3. **Interaction Patterns**
   - "Mobile-first or desktop-first?"
   - Recommend: Mobile-first unless B2B dashboard

4. **Accessibility**
   - "Any accessibility requirements?"
   - Recommend: Always aim for WCAG 2.1 AA minimum

**Output for SPEC.md**:
- Design References section with local screenshot paths
- Brand personality description
- Responsive strategy
- Accessibility notes

---

## Phase 5: Technical Architecture (The "How")

**Goal**: Define the full tech stack with specific tools and pricing.

Read `references/tech-stack-guide.md` for recommendations.

Ask these questions:

1. **Constraints**
   - "Any tech stack preferences or constraints?"
   - "Are you comfortable with: JavaScript/TypeScript, Python, or other?"

2. **Scale**
   - "Expected user volume? (100s, 1000s, millions)"
   - This determines infrastructure choices

3. **Real-time Features**
   - "Real-time features needed? (live updates, chat, collaboration)"
   - If yes, recommend: Supabase Realtime or Convex

4. **Integrations**
   - "Third-party integrations required?"
   - Common: Payments (Stripe), Email (Resend), Auth (Clerk), Analytics (PostHog)

Based on answers, recommend a complete stack with pricing:

**For SaaS Web Apps**:
| Layer | Technology | Cost |
|-------|------------|------|
| Frontend | Next.js 14 + Tailwind + shadcn/ui | Free |
| Backend | Supabase | $0 → $25/mo |
| Auth | Supabase Auth | Included |
| Payments | Lemon Squeezy | 5% + 50¢ |
| Hosting | Vercel | $0 → $20/mo |

**Output for SPEC.md**:
- Technical Architecture section
- Stack table with reasoning
- Estimated monthly costs
- Database schema outline
- Auth flow description

---

## Phase 6: Business & Operations (The "Sustainability")

**Goal**: Ensure the project can sustain itself.

Ask these questions:

1. **Pricing Model**
   - "Free, freemium, or paid from day one?"
   - Recommend: Freemium if building audience, Paid if B2B

2. **Maintenance**
   - "Who maintains this after launch?"
   - Consider: Solo founder, team, or outsourced

3. **Success Metrics**
   - "What metrics define success?"
   - Examples: Users, Revenue, Engagement, NPS

**Output for SPEC.md**:
- Pricing Model section
- Success Metrics table
- Maintenance notes

---

## SPEC.md Generation

After all phases complete:

1. Read `assets/SPEC-template.md` for the template structure
2. Fill in all sections with collected information
3. Include local paths to organized screenshots
4. Write to `{project-folder}/SPEC.md`

### Final Checklist

Before saving SPEC.md, verify:
- [ ] Executive summary captures the essence (2-3 sentences)
- [ ] Problem statement is clear and specific
- [ ] Target audience persona is detailed
- [ ] MVP features are prioritized (not a wish list)
- [ ] Design references are organized and linked
- [ ] Tech stack is complete with pricing
- [ ] Success metrics are measurable
- [ ] Open questions are documented

---

## Screenshot Organization

When user provides design inspiration:

1. Ask: "What category is this screenshot? (layout, colors, typography, interactions)"
2. Run the organize script:
   ```bash
   python3 scripts/organize_references.py copy \
     --source "/path/to/screenshot.png" \
     --dest "{project-folder}/screenshots/{category}/" \
     --name "descriptive-name.png"
   ```
3. Reference in SPEC.md: `![Description](./screenshots/{category}/name.png)`

---

## Resources

- `references/interview-questions.md` - Complete question bank
- `references/tech-stack-guide.md` - Stack recommendations with pricing
- `references/spec-sections.md` - What each SPEC section needs
- `assets/SPEC-template.md` - Ready-to-fill template
