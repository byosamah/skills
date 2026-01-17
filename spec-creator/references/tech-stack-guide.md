# Tech Stack Guide

Recommended technology stacks by project type with current pricing (as of 2025).

---

## SaaS Web Applications

### Recommended Stack (Modern, Cost-Effective)

| Layer | Technology | Why | Cost |
|-------|------------|-----|------|
| **Frontend** | Next.js 14 + React 19 | Server components, great DX | Free |
| **Styling** | Tailwind CSS + shadcn/ui | Rapid development, accessible components | Free |
| **Backend** | Supabase | Postgres + Auth + Realtime + Storage | $0 → $25/mo |
| **Auth** | Supabase Auth | Included, social logins, magic links | Included |
| **Payments** | Lemon Squeezy | Handles tax/VAT globally, Arab region support | 5% + 50¢ |
| **Email** | Resend | Developer-friendly, great deliverability | $0 → $20/mo |
| **Hosting** | Vercel | Zero-config deploys, edge functions | $0 → $20/mo |
| **Analytics** | PostHog | Privacy-friendly, self-hostable | $0 → $450/mo |

**Total Monthly Cost**: $0 (free tier) → ~$100/mo (scaling)

### Alternative: Convex Stack

| Layer | Technology | Why | Cost |
|-------|------------|-----|------|
| **Frontend** | Next.js 14 + React 19 | Same as above | Free |
| **Backend** | Convex | Real-time by default, TypeScript end-to-end | $0 → $25/mo |
| **Auth** | Clerk | Beautiful UI, social + passwordless | $0 → $25/mo |
| **Payments** | Stripe | Industry standard, more control | 2.9% + 30¢ |

**When to choose Convex over Supabase**:
- Real-time collaboration is core feature
- Want TypeScript everywhere (no SQL)
- Prefer serverless functions over edge

---

## Marketing Websites

### Recommended Stack

| Layer | Technology | Why | Cost |
|-------|------------|-----|------|
| **Framework** | Astro | Fast, content-focused, partial hydration | Free |
| **Styling** | Tailwind CSS | Rapid development | Free |
| **CMS** | Sanity | Great for content teams, flexible | $0 → $99/mo |
| **Forms** | Formspree or Tally | No backend needed | Free tier |
| **Hosting** | Vercel or Netlify | CDN, fast | Free tier |
| **Analytics** | Plausible | Privacy-first, simple | $9/mo |

**Total Monthly Cost**: $0 → ~$110/mo

### Alternative: Simple Stack (No CMS)

| Layer | Technology | Cost |
|-------|------------|------|
| **Framework** | Astro | Free |
| **Content** | Markdown files in repo | Free |
| **Hosting** | Vercel | Free |

**Best for**: Developer portfolios, landing pages, simple sites

---

## Mobile Applications

### Cross-Platform (Recommended for Most)

| Layer | Technology | Why | Cost |
|-------|------------|-----|------|
| **Framework** | React Native + Expo | Write once, deploy iOS/Android | Free |
| **Backend** | Supabase | Same as web, real-time sync | $0 → $25/mo |
| **Auth** | Supabase Auth | Magic links work great on mobile | Included |
| **Push** | Expo Notifications | Unified push for iOS/Android | Free tier |
| **Distribution** | App Store + Play Store | Required for native apps | $99/yr + $25 |

**Total First Year Cost**: ~$150 + hosting

### Native iOS Only

| Layer | Technology | Why | Cost |
|-------|------------|-----|------|
| **Framework** | SwiftUI | Best iOS experience | Free |
| **Backend** | Supabase | Works great with Swift | $0 → $25/mo |
| **Distribution** | App Store | Apple requirement | $99/yr |

---

## E-commerce

### Recommended Stack

| Layer | Technology | Why | Cost |
|-------|------------|-----|------|
| **Frontend** | Next.js + Tailwind | Fast, SEO-friendly | Free |
| **Backend** | Medusa.js | Open-source Shopify alternative | Free (self-hosted) |
| **Payments** | Stripe | Industry standard | 2.9% + 30¢ |
| **Hosting** | Vercel + Railway | Frontend + Backend | ~$25/mo |

### Alternative: Shopify (No-Code)

| Option | Cost |
|--------|------|
| Basic | $39/mo |
| Shopify | $105/mo |
| Advanced | $399/mo |

**When to choose Shopify**: Speed to market > customization

---

## Database Selection Guide

| Database | Best For | Scaling | Cost |
|----------|----------|---------|------|
| **Supabase (Postgres)** | General purpose, relational | Vertical first | $0 → $25/mo |
| **PlanetScale (MySQL)** | High-scale, branching | Horizontal | $0 → $29/mo |
| **MongoDB Atlas** | Flexible schemas | Horizontal | $0 → $57/mo |
| **Turso (SQLite)** | Edge, low-latency | Edge replication | $0 → $29/mo |
| **Convex** | Real-time, reactive | Automatic | $0 → $25/mo |

**Recommendation**: Start with Supabase unless you have specific needs.

---

## Authentication Providers

| Provider | Best For | Pricing |
|----------|----------|---------|
| **Supabase Auth** | Already using Supabase | Included |
| **Clerk** | Beautiful UI, enterprise features | $0 → $25/mo |
| **Auth0** | Enterprise, compliance | $23/mo+ |
| **NextAuth/Auth.js** | Self-hosted, full control | Free |
| **Firebase Auth** | Already using Firebase | Free tier |

**Recommendation**: Use Supabase Auth if using Supabase, Clerk if not.

---

## Payment Processors

| Provider | Transaction Fee | Best For |
|----------|-----------------|----------|
| **Stripe** | 2.9% + 30¢ | Full control, global |
| **Lemon Squeezy** | 5% + 50¢ | SaaS, handles tax globally |
| **Paddle** | 5% + 50¢ | Similar to Lemon Squeezy |
| **Gumroad** | 10% | Digital products, simple |

**Arab Region Note**: Lemon Squeezy and Paddle handle VAT/tax for MENA region.

---

## Hosting Comparison

| Provider | Best For | Free Tier | Paid From |
|----------|----------|-----------|-----------|
| **Vercel** | Next.js, frontend | 100GB/mo | $20/mo |
| **Netlify** | Static sites, Astro | 100GB/mo | $19/mo |
| **Railway** | Backends, databases | $5 credit | Usage-based |
| **Fly.io** | Edge, containers | $5 credit | Usage-based |
| **Render** | Full-stack apps | 750 hrs/mo | $7/mo |
| **Cloudflare Pages** | Static, Workers | Unlimited | Free |

---

## Recommended Starter Packages

### 1. "Free Forever" Starter
| Component | Choice |
|-----------|--------|
| Frontend | Next.js on Vercel (free) |
| Backend | Supabase free tier |
| Auth | Supabase Auth |
| Analytics | Plausible ($9) or self-host |

**Cost**: $0-9/mo

### 2. "Indie Hacker" Stack
| Component | Choice |
|-----------|--------|
| Frontend | Next.js + shadcn/ui |
| Backend | Supabase Pro |
| Payments | Lemon Squeezy |
| Email | Resend |

**Cost**: ~$50/mo

### 3. "Startup" Stack
| Component | Choice |
|-----------|--------|
| Frontend | Next.js + Tailwind |
| Backend | Supabase Pro or Convex |
| Auth | Clerk |
| Payments | Stripe |
| Analytics | PostHog |

**Cost**: ~$100-200/mo

---

## MENA/Arabic Considerations

### RTL Support
- Tailwind CSS has built-in RTL utilities (`rtl:` prefix)
- shadcn/ui components support RTL
- Next.js supports `dir="rtl"` on html element

### Arabic Typography
- Recommended fonts: IBM Plex Arabic, Noto Kufi Arabic, Cairo
- Use Google Fonts or self-host for better performance

### Payment Processing
- Stripe supports most MENA countries
- Lemon Squeezy handles local tax compliance
- Consider local payment methods (Mada, STC Pay) for Saudi Arabia

### Hosting
- Vercel and Cloudflare have edge nodes in MENA
- Consider Cloudflare R2 for asset storage (no egress fees)
