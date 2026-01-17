# Lemon Squeezy Webhook Handling Guide

> **Reusable Scripts Available:** See [`../scripts/verify-webhook.js`](../scripts/verify-webhook.js) for ready-to-use webhook signature verification.

Complete guide to setting up and handling Lemon Squeezy webhooks securely.

---

## Table of Contents

- [Why Webhooks Are Essential](#why-webhooks-are-essential)
- [Setting Up Webhooks](#setting-up-webhooks)
  - [Step 1: Create Webhook Endpoint in Dashboard](#step-1-create-webhook-endpoint-in-dashboard)
  - [Step 2: Configure Events](#step-2-configure-events)
- [All Webhook Events](#all-webhook-events)
  - [Order Events](#order-events)
  - [Subscription Events](#subscription-events)
  - [Payment Events](#payment-events)
  - [License Events](#license-events)
- [Webhook Payload Structure](#webhook-payload-structure)
  - [Key Fields](#key-fields)
- [Example Payloads](#example-payloads)
  - [subscription_created](#subscription_created)
  - [order_created](#order_created)
  - [subscription_payment_failed](#subscription_payment_failed)
- [Signature Verification (CRITICAL!)](#signature-verification-critical)
  - [How It Works](#how-it-works)
  - [Verification Code (Node.js)](#verification-code-nodejs)
  - [Common Mistakes](#common-mistakes)
- [Best Practices](#best-practices)
  - [1. Return 200 Immediately](#1-return-200-immediately)
  - [2. Implement Idempotency](#2-implement-idempotency)
  - [3. Store Webhook Data Locally](#3-store-webhook-data-locally)
  - [4. Handle Retries](#4-handle-retries)
- [Framework-Specific Handlers](#framework-specific-handlers)
  - [Next.js (App Router)](#nextjs-app-router)
  - [Express.js](#expressjs)
  - [Vercel Serverless](#vercel-serverless)
  - [Supabase Edge Functions](#supabase-edge-functions)
- [Testing Webhooks](#testing-webhooks)
  - [Local Development with ngrok](#local-development-with-ngrok)
  - [Simulate Webhooks from Dashboard](#simulate-webhooks-from-dashboard)
  - [Test Mode](#test-mode)
- [Webhook Event Cheat Sheet](#webhook-event-cheat-sheet)
  - [For SaaS (Grant/Revoke Access)](#for-saas-grantrevoke-access)
  - [For Digital Downloads (One-Time)](#for-digital-downloads-one-time)
  - [For License Keys](#for-license-keys)

---

## Why Webhooks Are Essential

Webhooks are **real-time notifications** that Lemon Squeezy sends to your server when events occur. Without webhooks, you'd need to constantly poll the API to check for changes.

**Webhooks tell you when:**
- A customer completes a purchase
- A subscription is created, renewed, or cancelled
- A payment fails or succeeds
- A license key is created

---

## Setting Up Webhooks

### Step 1: Create Webhook Endpoint in Dashboard

1. Go to **Settings → Webhooks** in Lemon Squeezy
2. Click **Add Webhook**
3. Enter your endpoint URL (e.g., `https://yourapp.com/api/webhooks/lemon-squeezy`)
4. Select the events you want to receive
5. Copy the **Signing Secret** (you'll need this!)

### Step 2: Configure Events

**Recommended events for SaaS:**
- `subscription_created`
- `subscription_updated`
- `subscription_cancelled`
- `subscription_resumed`
- `subscription_expired`
- `subscription_payment_success`
- `subscription_payment_failed`

**Recommended events for Digital Downloads:**
- `order_created`
- `order_refunded`

**Recommended events for Software/Licenses:**
- `license_key_created`
- `license_key_updated`
- `order_created`

---

## All Webhook Events

### Order Events

| Event | When It Fires | Use Case |
|-------|---------------|----------|
| `order_created` | Customer completes one-time purchase | Grant access, send welcome email |
| `order_refunded` | Full or partial refund issued | Revoke access, update records |

### Subscription Events

| Event | When It Fires | Use Case |
|-------|---------------|----------|
| `subscription_created` | New subscription starts | Create user account, grant premium |
| `subscription_updated` | Any subscription data changes | Sync plan changes, update status |
| `subscription_cancelled` | User cancels (grace period starts) | Send retention email, mark for cancellation |
| `subscription_resumed` | Cancelled subscription is resumed | Re-enable access, clear cancellation |
| `subscription_expired` | Subscription fully ends | Revoke premium access |
| `subscription_paused` | Subscription is paused | Optionally pause access |
| `subscription_unpaused` | Subscription is unpaused | Restore full access |

### Payment Events

| Event | When It Fires | Use Case |
|-------|---------------|----------|
| `subscription_payment_success` | Renewal payment succeeds | Extend access, send receipt |
| `subscription_payment_failed` | Renewal payment fails | Send payment reminder |
| `subscription_payment_recovered` | Failed payment recovered | Re-enable access |
| `subscription_payment_refunded` | Renewal refunded | Adjust billing records |

### License Events

| Event | When It Fires | Use Case |
|-------|---------------|----------|
| `license_key_created` | New license generated | Send license to customer |
| `license_key_updated` | License modified | Sync license data |

---

## Webhook Payload Structure

All webhooks follow this structure:

```json
{
  "meta": {
    "event_name": "subscription_created",
    "custom_data": {
      "user_id": "123"
    }
  },
  "data": {
    "type": "subscriptions",
    "id": "1",
    "attributes": {
      // Full subscription/order/license object
    },
    "relationships": {
      "store": { "links": { "related": "..." } },
      "customer": { "links": { "related": "..." } }
    },
    "links": {
      "self": "https://api.lemonsqueezy.com/v1/subscriptions/1"
    }
  }
}
```

### Key Fields

- `meta.event_name` - The event type (e.g., `subscription_created`)
- `meta.custom_data` - Custom data you passed during checkout
- `data.type` - Resource type (`subscriptions`, `orders`, `license-keys`)
- `data.id` - Lemon Squeezy resource ID
- `data.attributes` - Full resource data

---

## Example Payloads

### subscription_created

```json
{
  "meta": {
    "event_name": "subscription_created",
    "custom_data": {
      "user_id": "abc123"
    }
  },
  "data": {
    "type": "subscriptions",
    "id": "12345",
    "attributes": {
      "store_id": 1,
      "customer_id": 100,
      "order_id": 500,
      "product_id": 10,
      "variant_id": 20,
      "product_name": "Pro Plan",
      "variant_name": "Monthly",
      "user_name": "John Doe",
      "user_email": "john@example.com",
      "status": "active",
      "card_brand": "visa",
      "card_last_four": "4242",
      "pause": null,
      "cancelled": false,
      "trial_ends_at": null,
      "billing_anchor": 15,
      "renews_at": "2024-02-15T00:00:00.000000Z",
      "ends_at": null,
      "created_at": "2024-01-15T10:30:00.000000Z",
      "updated_at": "2024-01-15T10:30:00.000000Z",
      "test_mode": false,
      "urls": {
        "update_payment_method": "https://mystore.lemonsqueezy.com/subscription/12345/payment-details?...",
        "customer_portal": "https://mystore.lemonsqueezy.com/billing?..."
      }
    }
  }
}
```

### order_created

```json
{
  "meta": {
    "event_name": "order_created",
    "custom_data": {
      "user_id": "abc123"
    }
  },
  "data": {
    "type": "orders",
    "id": "500",
    "attributes": {
      "store_id": 1,
      "customer_id": 100,
      "identifier": "abc123-def456-ghi789",
      "order_number": 1001,
      "user_name": "John Doe",
      "user_email": "john@example.com",
      "currency": "USD",
      "subtotal": 2999,
      "discount_total": 0,
      "tax": 0,
      "total": 2999,
      "status": "paid",
      "refunded": false,
      "first_order_item": {
        "id": 1,
        "order_id": 500,
        "product_id": 10,
        "variant_id": 20,
        "product_name": "Ultimate Template Pack",
        "variant_name": "Standard"
      },
      "created_at": "2024-01-15T10:30:00.000000Z"
    }
  }
}
```

### subscription_payment_failed

```json
{
  "meta": {
    "event_name": "subscription_payment_failed",
    "custom_data": {
      "user_id": "abc123"
    }
  },
  "data": {
    "type": "subscription-invoices",
    "id": "999",
    "attributes": {
      "store_id": 1,
      "subscription_id": 12345,
      "billing_reason": "renewal",
      "card_brand": "visa",
      "card_last_four": "4242",
      "currency": "USD",
      "total": 999,
      "status": "pending",
      "created_at": "2024-02-15T00:00:00.000000Z"
    }
  }
}
```

---

## Signature Verification (CRITICAL!)

**Why verify signatures?**
- Proves the webhook came from Lemon Squeezy
- Prevents attackers from faking webhooks
- Essential for security

### How It Works

1. Lemon Squeezy creates HMAC-SHA256 hash of request body
2. Uses your **Signing Secret** as the key
3. Sends hash in `X-Signature` header
4. You recreate the hash and compare

### Verification Code (Node.js)

> **Pre-built script available:** See [`../scripts/verify-webhook.js`](../scripts/verify-webhook.js)

```javascript
import crypto from 'crypto';

function verifyWebhookSignature(rawBody, signature, secret) {
  // Create HMAC with your signing secret
  const hmac = crypto.createHmac('sha256', secret);

  // Hash the raw request body
  const digest = Buffer.from(
    hmac.update(rawBody).digest('hex'),
    'utf8'
  );

  // Convert header signature to buffer
  const headerSignature = Buffer.from(signature || '', 'utf8');

  // Use timing-safe comparison (prevents timing attacks)
  try {
    return crypto.timingSafeEqual(digest, headerSignature);
  } catch {
    return false;  // Buffers have different lengths
  }
}

// Usage
const isValid = verifyWebhookSignature(
  request.rawBody,  // Must be raw string, not parsed JSON
  request.headers['x-signature'],
  process.env.LEMON_SQUEEZY_WEBHOOK_SECRET
);

if (!isValid) {
  throw new Error('Invalid webhook signature');
}
```

### Common Mistakes

```javascript
// ❌ WRONG - Using parsed body
const isValid = verifySignature(JSON.stringify(req.body), signature, secret);

// ❌ WRONG - Using === comparison
if (digest === signature) { ... }

// ✅ CORRECT - Use raw body and timingSafeEqual
const isValid = verifySignature(req.rawBody, signature, secret);
```

---

## Best Practices

### 1. Return 200 Immediately

Lemon Squeezy expects a response within 15 seconds. Always return 200 first, then process.

```javascript
app.post('/webhook', async (req, res) => {
  // Return 200 immediately
  res.status(200).json({ received: true });

  // Process asynchronously
  processWebhookAsync(req.body);
});
```

### 2. Implement Idempotency

Webhooks can be sent multiple times. Handle duplicates gracefully.

```javascript
async function processWebhook(event) {
  // Create unique event ID
  const eventId = `${event.meta.event_name}-${event.data.id}-${event.data.attributes.updated_at}`;

  // Check if already processed
  const existing = await db.webhookEvents.findOne({ event_id: eventId });
  if (existing) {
    console.log('Webhook already processed:', eventId);
    return;
  }

  // Mark as processing
  await db.webhookEvents.create({
    event_id: eventId,
    event_name: event.meta.event_name,
    processed: false
  });

  // Process the event
  await handleEvent(event);

  // Mark as processed
  await db.webhookEvents.update({ event_id: eventId }, { processed: true });
}
```

### 3. Store Webhook Data Locally

Save the webhook before processing. This helps with debugging and retry logic.

```javascript
async function handleWebhook(event) {
  // Save to database first
  const webhookRecord = await db.webhooks.create({
    event_name: event.meta.event_name,
    payload: event,
    received_at: new Date(),
    processed: false
  });

  // Queue for processing
  await queue.add('process-webhook', { webhookId: webhookRecord.id });
}
```

### 4. Handle Retries

Lemon Squeezy retries failed webhooks up to 4 times. Make sure your handler can handle this.

```javascript
// If your handler fails, Lemon Squeezy will retry
// Ensure your logic is idempotent (safe to run multiple times)
```

---

## Framework-Specific Handlers

### Next.js (App Router)

```typescript
// app/api/webhooks/lemon-squeezy/route.ts
import crypto from 'crypto';
import { NextRequest, NextResponse } from 'next/server';

export async function POST(request: NextRequest) {
  // Get raw body as text (important!)
  const rawBody = await request.text();
  const signature = request.headers.get('x-signature');

  // Verify signature
  const secret = process.env.LEMON_SQUEEZY_WEBHOOK_SECRET!;
  const hmac = crypto.createHmac('sha256', secret);
  const digest = Buffer.from(hmac.update(rawBody).digest('hex'), 'utf8');
  const sig = Buffer.from(signature || '', 'utf8');

  if (!crypto.timingSafeEqual(digest, sig)) {
    return NextResponse.json(
      { error: 'Invalid signature' },
      { status: 401 }
    );
  }

  // Parse the verified body
  const event = JSON.parse(rawBody);

  // Handle based on event type
  switch (event.meta.event_name) {
    case 'subscription_created':
      await handleSubscriptionCreated(event);
      break;
    case 'subscription_updated':
      await handleSubscriptionUpdated(event);
      break;
    case 'subscription_cancelled':
      await handleSubscriptionCancelled(event);
      break;
    case 'subscription_expired':
      await handleSubscriptionExpired(event);
      break;
    case 'subscription_payment_success':
      await handlePaymentSuccess(event);
      break;
    case 'subscription_payment_failed':
      await handlePaymentFailed(event);
      break;
    case 'order_created':
      await handleOrderCreated(event);
      break;
    default:
      console.log('Unhandled event:', event.meta.event_name);
  }

  return NextResponse.json({ received: true });
}
```

### Express.js

```javascript
// routes/webhooks.js
import express from 'express';
import crypto from 'crypto';

const router = express.Router();

// Important: Use raw body parser for this route
router.post(
  '/lemon-squeezy',
  express.raw({ type: 'application/json' }),
  async (req, res) => {
    const signature = req.headers['x-signature'];
    const rawBody = req.body.toString();

    // Verify signature
    const secret = process.env.LEMON_SQUEEZY_WEBHOOK_SECRET;
    const hmac = crypto.createHmac('sha256', secret);
    const digest = Buffer.from(hmac.update(rawBody).digest('hex'), 'utf8');
    const sig = Buffer.from(signature || '', 'utf8');

    if (!crypto.timingSafeEqual(digest, sig)) {
      return res.status(401).json({ error: 'Invalid signature' });
    }

    // Parse verified body
    const event = JSON.parse(rawBody);

    // Return 200 immediately
    res.status(200).json({ received: true });

    // Process async
    try {
      await processWebhookEvent(event);
    } catch (error) {
      console.error('Webhook processing error:', error);
    }
  }
);

export default router;
```

### Vercel Serverless

```typescript
// api/webhooks/lemon-squeezy.ts
import type { VercelRequest, VercelResponse } from '@vercel/node';
import crypto from 'crypto';

// Disable body parsing to get raw body
export const config = {
  api: {
    bodyParser: false
  }
};

async function getRawBody(req: VercelRequest): Promise<string> {
  return new Promise((resolve, reject) => {
    let data = '';
    req.on('data', (chunk) => {
      data += chunk;
    });
    req.on('end', () => {
      resolve(data);
    });
    req.on('error', reject);
  });
}

export default async function handler(
  req: VercelRequest,
  res: VercelResponse
) {
  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  const rawBody = await getRawBody(req);
  const signature = req.headers['x-signature'] as string;

  // Verify signature
  const secret = process.env.LEMON_SQUEEZY_WEBHOOK_SECRET!;
  const hmac = crypto.createHmac('sha256', secret);
  const digest = Buffer.from(hmac.update(rawBody).digest('hex'), 'utf8');
  const sig = Buffer.from(signature || '', 'utf8');

  if (!crypto.timingSafeEqual(digest, sig)) {
    return res.status(401).json({ error: 'Invalid signature' });
  }

  const event = JSON.parse(rawBody);

  // Handle event
  await processEvent(event);

  return res.status(200).json({ received: true });
}
```

### Supabase Edge Functions

**⚠️ CRITICAL:** Supabase Edge Functions require JWT authentication by default. External webhooks (like Lemon Squeezy) don't send Supabase auth headers, so you MUST deploy with `--no-verify-jwt`.

```typescript
// supabase/functions/lemon-squeezy-webhook/index.ts
import { serve } from 'https://deno.land/std@0.168.0/http/server.ts';
import { createClient } from 'https://esm.sh/@supabase/supabase-js@2';

// Verify signature using HMAC-SHA256
async function verifySignature(
  rawBody: string,
  signature: string | null,
  secret: string
): Promise<boolean> {
  if (!signature) return false;

  const encoder = new TextEncoder();
  const key = await crypto.subtle.importKey(
    'raw',
    encoder.encode(secret),
    { name: 'HMAC', hash: 'SHA-256' },
    false,
    ['sign']
  );

  const signatureBuffer = await crypto.subtle.sign(
    'HMAC',
    key,
    encoder.encode(rawBody)
  );

  const hashArray = Array.from(new Uint8Array(signatureBuffer));
  const hashHex = hashArray.map((b) => b.toString(16).padStart(2, '0')).join('');

  return hashHex === signature;
}

serve(async (req) => {
  if (req.method !== 'POST') {
    return new Response(JSON.stringify({ error: 'Method not allowed' }), {
      status: 405,
      headers: { 'Content-Type': 'application/json' },
    });
  }

  try {
    const rawBody = await req.text();
    const signature = req.headers.get('x-signature');
    const webhookSecret = Deno.env.get('LEMON_SQUEEZY_WEBHOOK_SECRET');

    if (!webhookSecret) {
      console.error('Missing LEMON_SQUEEZY_WEBHOOK_SECRET');
      return new Response(
        JSON.stringify({ error: 'Webhook secret not configured' }),
        { status: 500, headers: { 'Content-Type': 'application/json' } }
      );
    }

    // Verify signature
    const isValid = await verifySignature(rawBody, signature, webhookSecret);
    if (!isValid) {
      return new Response(
        JSON.stringify({ error: 'Invalid signature' }),
        { status: 401, headers: { 'Content-Type': 'application/json' } }
      );
    }

    // Parse the verified body
    const payload = JSON.parse(rawBody);
    const { meta, data } = payload;
    const eventName = meta.event_name;
    const userId = meta.custom_data?.user_id;

    // Initialize Supabase client with service role key (bypasses RLS)
    const supabase = createClient(
      Deno.env.get('SUPABASE_URL')!,
      Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!,
      { auth: { persistSession: false } }
    );

    // Handle events
    switch (eventName) {
      case 'subscription_created':
        await supabase
          .from('profiles')
          .update({ is_premium: true, subscription_status: 'active' })
          .eq('id', userId);
        break;
      case 'subscription_cancelled':
        await supabase
          .from('profiles')
          .update({ subscription_status: 'cancelled' })
          .eq('id', userId);
        break;
      case 'subscription_expired':
        await supabase
          .from('profiles')
          .update({ is_premium: false, subscription_status: 'expired' })
          .eq('id', userId);
        break;
      // Add more event handlers as needed
    }

    return new Response(
      JSON.stringify({ received: true }),
      { status: 200, headers: { 'Content-Type': 'application/json' } }
    );

  } catch (error) {
    console.error('Webhook error:', error);
    return new Response(
      JSON.stringify({ error: 'Internal server error' }),
      { status: 500, headers: { 'Content-Type': 'application/json' } }
    );
  }
});
```

**Deployment (don't forget --no-verify-jwt!):**

```bash
# 1. Set secrets
supabase secrets set LEMON_SQUEEZY_WEBHOOK_SECRET="your_webhook_signing_secret"

# 2. Deploy with --no-verify-jwt (CRITICAL!)
supabase functions deploy lemon-squeezy-webhook --no-verify-jwt

# 3. Verify deployment
supabase functions list

# 4. Configure webhook URL in Lemon Squeezy:
#    https://your-project-ref.supabase.co/functions/v1/lemon-squeezy-webhook
```

**Common Supabase mistake:**
```bash
# ❌ WRONG - Will return "Missing authorization header" to Lemon Squeezy
supabase functions deploy lemon-squeezy-webhook

# ✅ CORRECT - Allows external webhooks through
supabase functions deploy lemon-squeezy-webhook --no-verify-jwt
```

---

## Testing Webhooks

### Local Development with ngrok

```bash
# 1. Start your local server
npm run dev

# 2. In another terminal, start ngrok
ngrok http 3000

# 3. Copy the ngrok URL (e.g., https://abc123.ngrok.io)
# 4. Add to Lemon Squeezy webhook settings:
#    https://abc123.ngrok.io/api/webhooks/lemon-squeezy
```

### Simulate Webhooks from Dashboard

1. Go to **Settings → Webhooks**
2. Click on your webhook
3. Click **Send test webhook**
4. Select event type
5. Click **Send**

### Test Mode

- Use test API keys
- Create test products
- All test data is isolated
- Use `4242 4242 4242 4242` for test card

---

## Webhook Event Cheat Sheet

### For SaaS (Grant/Revoke Access)

```javascript
// subscription_created → Grant access
user.isPremium = true;

// subscription_cancelled → Keep access until ends_at
user.accessExpiresAt = subscription.ends_at;

// subscription_expired → Revoke access
user.isPremium = false;

// subscription_resumed → Restore access
user.isPremium = true;
user.accessExpiresAt = null;
```

### For Digital Downloads (One-Time)

```javascript
// order_created → Grant access to purchased product
user.purchasedProducts.push(order.first_order_item.product_id);

// order_refunded → Revoke access
user.purchasedProducts.remove(order.first_order_item.product_id);
```

### For License Keys

```javascript
// license_key_created → Send to customer
sendLicenseEmail(user.email, licenseKey.key);

// Store for reference
licenses.create({
  key: licenseKey.key,
  userId: customData.user_id,
  productId: licenseKey.product_id
});
```
