---
name: lemon-squeezy
description: Implement Lemon Squeezy payments, subscriptions, webhooks, and license keys. Use when setting up checkout flows, processing payments, handling subscription lifecycle events, creating pricing pages, or validating licenses. Covers Next.js App Router, React/Vite, and Node.js/Express implementations for SaaS, digital downloads, and software products.
context: fork
---

# Lemon Squeezy Implementation

Integrate Lemon Squeezy payments into any digital product.

---

## Quick Start Checklist

Before implementing, ensure you have:
- Lemon Squeezy account at https://lemonsqueezy.com
- Store created in the dashboard
- Product(s) with pricing configured
- API key from Settings → API
- Webhook signing secret for secure handling

**Required environment variables:**
```env
LEMON_SQUEEZY_API_KEY=your_api_key
LEMON_SQUEEZY_WEBHOOK_SECRET=your_signing_secret
LEMON_SQUEEZY_STORE_ID=your_store_id
```

---

## Implementation Decision Tree

**What are you building?**

| Product Type | Key Features | Start Here |
|--------------|--------------|------------|
| **SaaS** | Subscriptions, premium features | [Next.js Guide](references/nextjs.md) or [React Guide](references/react.md) |
| **Digital Downloads** | One-time payments, lifetime access | [API Reference](references/api.md#checkouts) |
| **Software/Plugins** | License key validation | [Node.js Guide](references/nodejs.md#license-validation-endpoint) |

---

## Reference Navigation

### By Framework
- **Next.js App Router** → [references/nextjs.md](references/nextjs.md)
- **React + Vite** → [references/react.md](references/react.md)
- **Node.js + Express** → [references/nodejs.md](references/nodejs.md)

### By Feature
- **API Endpoints** → [references/api.md](references/api.md)
- **Webhook Handling** → [references/webhooks.md](references/webhooks.md)
- **Troubleshooting** → [references/troubleshooting.md](references/troubleshooting.md)

### Reusable Scripts
- **Webhook Verification** → [scripts/verify-webhook.js](scripts/verify-webhook.js)
- **API Client Class** → [scripts/lemon-squeezy-client.js](scripts/lemon-squeezy-client.js)

### Quick Search
```bash
# Find API endpoints
grep -i "createCheckout" references/api.md

# Find webhook events
grep -i "subscription_created" references/webhooks.md

# Find troubleshooting
grep -i "401\|signature" references/troubleshooting.md
```

---

## Core Concepts

### API Basics
- **Base URL:** `https://api.lemonsqueezy.com/v1/`
- **Format:** JSON:API specification
- **Auth:** Bearer token in Authorization header
- **Rate limit:** 300 requests/minute

### Subscription Statuses

| Status | Has Access? | Action |
|--------|-------------|--------|
| `active` | Yes | Full access |
| `on_trial` | Yes | Trial period |
| `cancelled` | Yes (until `ends_at`) | Keep access until expiry |
| `past_due` | Grace period | Send payment reminder |
| `expired` | No | Revoke access |

### Key Terminology
- **Variant** = A pricing option (e.g., "Monthly", "Yearly")
- **Checkout** = Payment page URL
- **Customer Portal** = Self-service billing management

---

## Security Requirements

1. **Never hardcode API keys** - Use environment variables
2. **Always verify webhook signatures** - Prevents fake webhooks
3. **Use test mode for development** - Isolates test data
4. **Handle idempotency** - Webhooks can be sent multiple times

See [Webhook Security](references/webhooks.md#signature-verification-critical) for implementation.

---

## Common Implementation Flows

### Flow 1: Simple Checkout (Marketing Site)
```
1. Get variant ID from Lemon Squeezy dashboard
2. Link to: https://your-store.lemonsqueezy.com/checkout/buy/{variant_id}
3. Set up webhook for order_created to grant access
```

### Flow 2: SaaS Subscription (User Accounts)
```
1. Create checkout via API with user_id in custom_data
2. Redirect user to checkout URL (or use overlay)
3. Handle subscription_created webhook → grant premium
4. Handle subscription_cancelled webhook → mark for expiry
5. Handle subscription_expired webhook → revoke premium
```

### Flow 3: License Key Software
```
1. Enable "Generate license keys" on product
2. Handle license_key_created webhook → store & email key
3. Implement /validate endpoint using Lemon Squeezy API
4. Check license in your software on startup
```

---

## Testing

1. Create test API key (Settings → API)
2. Create test products (toggle "Test mode")
3. Use test card: `4242 4242 4242 4242`
4. Use ngrok for local webhook testing
5. Simulate webhooks from dashboard

See [Troubleshooting](references/troubleshooting.md) for common issues.
