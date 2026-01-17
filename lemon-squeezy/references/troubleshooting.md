# Lemon Squeezy Troubleshooting Guide

Common issues, errors, and solutions when implementing Lemon Squeezy.

---

## Table of Contents

- [Common Errors](#common-errors)
  - [1. "Invalid API Key" / 401 Unauthorized](#1-invalid-api-key--401-unauthorized)
  - [2. Webhook Signature Mismatch](#2-webhook-signature-mismatch)
  - [3. "Rate Limit Exceeded" / 429 Error](#3-rate-limit-exceeded--429-error)
  - [4. Checkout Not Working](#4-checkout-not-working)
  - [5. Webhooks Not Receiving](#5-webhooks-not-receiving)
  - [6. Custom Data Not Received in Webhook](#6-custom-data-not-received-in-webhook)
  - [7. Subscription Status Not Updating](#7-subscription-status-not-updating)
  - [8. License Key Validation Failing](#8-license-key-validation-failing)
- [Debugging Tips](#debugging-tips)
  - [Enable Detailed Logging](#enable-detailed-logging)
  - [Test Mode Checklist](#test-mode-checklist)
  - [Local Testing with ngrok](#local-testing-with-ngrok)
  - [Simulate Webhook Events](#simulate-webhook-events)
- [FAQ](#faq)
  - [How do I handle failed payments?](#q-how-do-i-handle-failed-payments)
  - [How do I change a subscription plan?](#q-how-do-i-change-a-subscription-plan)
  - [How do I pause a subscription?](#q-how-do-i-pause-a-subscription)
  - [How do I issue a refund?](#q-how-do-i-issue-a-refund)
  - [Can customers manage their own subscriptions?](#q-can-customers-manage-their-own-subscriptions)
  - [How do I apply a discount code?](#q-how-do-i-apply-a-discount-code)
  - [How do I get the receipt/invoice URL?](#q-how-do-i-get-the-receiptinvoice-url)
- [Getting Help](#getting-help)

Common issues, errors, and solutions when implementing Lemon Squeezy.

---

## Common Errors

### 1. "Invalid API Key" / 401 Unauthorized

**Symptoms:**
- API calls return 401 status
- Error message: "Unauthenticated"

**Causes & Solutions:**

| Cause | Solution |
|-------|----------|
| Wrong API key | Double-check key in Lemon Squeezy Settings → API |
| Missing `Bearer` prefix | Use `Authorization: Bearer YOUR_KEY` |
| Test key on live data | Use test key for test mode, live key for production |
| Key was rotated | Generate new key if old one was deleted |
| Environment variable not loading | Check `.env` file and restart server |

```javascript
// ✅ Correct
'Authorization': `Bearer ${process.env.LEMON_SQUEEZY_API_KEY}`

// ❌ Wrong - missing Bearer
'Authorization': process.env.LEMON_SQUEEZY_API_KEY
```

---

### 2. Webhook Signature Mismatch

**Symptoms:**
- Webhook verification fails
- Custom error: "Invalid signature"

**Causes & Solutions:**

| Cause | Solution |
|-------|----------|
| Wrong webhook secret | Copy from Settings → Webhooks → your webhook |
| Parsed body instead of raw | Use raw body string for verification |
| Body modified before verification | Verify before any JSON parsing |
| Using `===` instead of `timingSafeEqual` | Always use timing-safe comparison |

```javascript
// ✅ Correct - raw body
router.post('/webhook', express.raw({ type: 'application/json' }), (req, res) => {
  const rawBody = req.body.toString();  // Raw string
  verifySignature(rawBody, signature, secret);
});

// ❌ Wrong - parsed body
router.post('/webhook', express.json(), (req, res) => {
  verifySignature(JSON.stringify(req.body), signature, secret);  // Will fail!
});
```

**Next.js specific:**
```typescript
// ✅ Correct
const rawBody = await request.text();

// ❌ Wrong
const body = await request.json();  // Don't parse first!
```

---

### 3. "Rate Limit Exceeded" / 429 Error

**Symptoms:**
- API returns 429 status
- Error message about rate limiting

**Solutions:**
1. **Check headers** for remaining calls:
   ```javascript
   const remaining = response.headers.get('X-Ratelimit-Remaining');
   ```

2. **Implement exponential backoff:**
   ```javascript
   async function apiCallWithRetry(fn, maxRetries = 3) {
     for (let i = 0; i < maxRetries; i++) {
       try {
         return await fn();
       } catch (error) {
         if (error.status === 429 && i < maxRetries - 1) {
           const delay = Math.pow(2, i) * 1000;  // 1s, 2s, 4s
           await new Promise(resolve => setTimeout(resolve, delay));
           continue;
         }
         throw error;
       }
     }
   }
   ```

3. **Cache API responses** when possible

4. **Batch operations** instead of many individual calls

---

### 4. Checkout Not Working

**Symptoms:**
- Checkout URL doesn't open
- Blank page on checkout
- Overlay doesn't appear

**Solutions:**

**Static URL issues:**
```
# Check URL format
https://[store-slug].lemonsqueezy.com/checkout/buy/[variant-id]

# Verify variant ID exists and is published
# Go to Products → your product → check variant ID
```

**Overlay not opening:**
```html
<!-- 1. Ensure Lemon.js is loaded -->
<script src="https://assets.lemonsqueezy.com/lemon.js" defer></script>

<!-- 2. Wait for script to load before calling -->
<script>
document.addEventListener('DOMContentLoaded', () => {
  // Now safe to use LemonSqueezy
  if (window.LemonSqueezy) {
    window.LemonSqueezy.Url.Open(checkoutUrl);
  }
});
</script>
```

**API checkout failing:**
```javascript
// Check required relationships
{
  data: {
    type: 'checkouts',
    relationships: {
      store: { data: { type: 'stores', id: storeId } },  // Required!
      variant: { data: { type: 'variants', id: variantId } }  // Required!
    }
  }
}
```

---

### 5. Webhooks Not Receiving

**Symptoms:**
- No webhook events arriving
- Events show as failed in dashboard

**Debugging Steps:**

1. **Check webhook URL is accessible:**
   ```bash
   curl -X POST https://your-domain.com/api/webhooks/lemon-squeezy
   # Should return something, not 404
   ```

2. **Verify HTTPS:** Lemon Squeezy requires HTTPS (except localhost)

3. **Check firewall/hosting:** Some hosts block webhook requests

4. **Local development:** Use ngrok:
   ```bash
   ngrok http 3000
   # Use https://xxx.ngrok.io/api/webhooks/lemon-squeezy
   ```

5. **Check webhook logs:** Settings → Webhooks → click webhook → "Recent deliveries"

6. **Return 200 quickly:** Lemon Squeezy times out after 15 seconds

---

### 5a. Supabase Edge Functions: "Missing authorization header" (401)

**⚠️ CRITICAL for Supabase users!**

**Symptoms:**
- Webhook logs in Lemon Squeezy show `401` error
- Error message: `{"code":401,"message":"Missing authorization header"}`
- Your webhook code is correct but never executes
- Manual testing with curl also returns 401

**Root Cause:**
Supabase Edge Functions **require JWT authentication by default**. When Lemon Squeezy sends a webhook:
1. It sends an `x-signature` header (for HMAC verification)
2. It does NOT send a Supabase `Authorization: Bearer <jwt>` header
3. Supabase blocks the request **before** it reaches your function code
4. Your signature verification code never runs

**Solution:**
Deploy your Edge Function with the `--no-verify-jwt` flag:

```bash
# Deploy without JWT verification
supabase functions deploy lemon-squeezy-webhook --no-verify-jwt
```

**Why this is safe:**
- Your function still verifies the `x-signature` header using HMAC-SHA256
- Only Lemon Squeezy knows your webhook signing secret
- Invalid signatures are rejected with 401
- This is the standard pattern for external webhooks (Stripe, etc.)

**Complete Supabase deployment checklist:**
```bash
# 1. Set the webhook secret
supabase secrets set LEMON_SQUEEZY_WEBHOOK_SECRET="your_secret_here"

# 2. Deploy with --no-verify-jwt flag
supabase functions deploy lemon-squeezy-webhook --no-verify-jwt

# 3. Verify it's deployed
supabase functions list

# 4. Test with curl (should NOT return "Missing authorization header")
curl -X POST "https://your-project.supabase.co/functions/v1/lemon-squeezy-webhook" \
  -H "Content-Type: application/json" \
  -d '{"test": true}'
# Expected: {"error":"Invalid signature"} (401) - this means your code IS running!
```

**Pro tip:** If you redeploy the function later, remember to include `--no-verify-jwt` again, or the issue will return!

---

### 6. Custom Data Not Received in Webhook

**Symptoms:**
- `event.meta.custom_data` is empty or undefined
- Can't match webhook to user

**Solutions:**

1. **Pass custom data during checkout:**
   ```javascript
   // API checkout
   checkout_data: {
     custom: {
       user_id: '123'  // Your data here
     }
   }

   // URL parameter
   ?checkout[custom][user_id]=123
   ```

2. **Access in webhook:**
   ```javascript
   const customData = event.meta.custom_data;
   const userId = customData?.user_id;
   ```

3. **Alternative: Match by email:**
   ```javascript
   const email = event.data.attributes.user_email;
   const user = await db.user.findByEmail(email);
   ```

---

### 7. Subscription Status Not Updating

**Symptoms:**
- User cancelled but still shows active
- Premium access not granted after purchase

**Debugging Steps:**

1. **Check webhook events are firing:**
   - Look in Lemon Squeezy dashboard → Settings → Webhooks → Recent deliveries

2. **Verify webhook events are selected:**
   - Make sure you've selected the right events (subscription_created, etc.)

3. **Check your handler logic:**
   ```javascript
   // Are you handling all status changes?
   switch (eventName) {
     case 'subscription_created':     // ✅
     case 'subscription_updated':     // ✅ Catch-all for changes
     case 'subscription_cancelled':   // ✅
     case 'subscription_expired':     // ✅ Actually revoke access here
   }
   ```

4. **Understand cancellation flow:**
   ```
   User cancels → subscription_cancelled fired → status = 'cancelled'
                                              → ends_at = future date
                                              → User STILL has access!

   ends_at date passes → subscription_expired fired → NOW revoke access
   ```

---

### 8. License Key Validation Failing

**Symptoms:**
- License shows as invalid
- Activation limit errors

**Solutions:**

1. **Check license status in dashboard:**
   - Go to Customers → find customer → License Keys

2. **Verify activation limit:**
   ```javascript
   const result = await validateLicense(key);
   if (!result.valid) {
     if (result.error === 'license_key_not_found') {
       // Key doesn't exist
     } else if (result.error === 'license_key_disabled') {
       // Key was disabled
     } else if (result.error === 'license_key_expired') {
       // Key expired
     }
   }
   ```

3. **For activation limit exceeded:**
   ```javascript
   // Deactivate old instance first
   await deactivateLicense(key, oldInstanceId);
   // Then activate new one
   await activateLicense(key, newInstanceName);
   ```

---

## Debugging Tips

### Enable Detailed Logging

```javascript
// Log all API responses
async function lemonSqueezyRequest(endpoint, options = {}) {
  console.log('Lemon Squeezy Request:', endpoint, options);

  const response = await fetch(`https://api.lemonsqueezy.com/v1${endpoint}`, {
    ...options,
    headers: {
      'Accept': 'application/vnd.api+json',
      'Content-Type': 'application/vnd.api+json',
      'Authorization': `Bearer ${process.env.LEMON_SQUEEZY_API_KEY}`,
      ...options.headers
    }
  });

  const data = await response.json();
  console.log('Lemon Squeezy Response:', response.status, data);

  return { response, data };
}
```

### Test Mode Checklist

1. ✅ Create test API key (has "test" in the name)
2. ✅ Create test products (toggle "Test mode" in dashboard)
3. ✅ Use test card: `4242 4242 4242 4242`
4. ✅ Any expiry date in future, any CVC
5. ✅ Test data is completely isolated

### Local Testing with ngrok

```bash
# 1. Install ngrok
npm install -g ngrok

# 2. Start your server
npm run dev  # or whatever starts your server

# 3. Start ngrok
ngrok http 3000

# 4. Copy the HTTPS URL (e.g., https://abc123.ngrok.io)

# 5. Update webhook URL in Lemon Squeezy:
#    https://abc123.ngrok.io/api/webhooks/lemon-squeezy

# 6. Send test webhook from dashboard
```

### Simulate Webhook Events

In Lemon Squeezy dashboard:
1. Go to Settings → Webhooks
2. Click on your webhook
3. Click "Send test webhook"
4. Select event type (e.g., subscription_created)
5. Click "Send"

---

## FAQ

### Q: How do I handle failed payments?

```javascript
// 1. Listen for subscription_payment_failed webhook
case 'subscription_payment_failed':
  // Update subscription status
  await db.subscription.update({
    where: { lemonSqueezyId: invoice.subscription_id },
    data: { status: 'past_due' }
  });

  // Send email reminder
  await sendEmail(user.email, 'Payment failed - please update your card');

  // Optional: Give grace period
  break;

// 2. Listen for subscription_payment_recovered (successful retry)
case 'subscription_payment_recovered':
  await db.subscription.update({
    where: { lemonSqueezyId: invoice.subscription_id },
    data: { status: 'active' }
  });
  break;
```

### Q: How do I change a subscription plan?

```javascript
// Via API
const response = await fetch(`${API_URL}/subscriptions/${subscriptionId}`, {
  method: 'PATCH',
  headers,
  body: JSON.stringify({
    data: {
      type: 'subscriptions',
      id: subscriptionId,
      attributes: {
        variant_id: newVariantId,
        // Proration options:
        // invoice_immediately: true,  // Charge now if upgrading
        // disable_prorations: true,   // No proration adjustment
      }
    }
  })
});
```

### Q: How do I pause a subscription?

```javascript
// Pause (stop billing)
await fetch(`${API_URL}/subscriptions/${id}`, {
  method: 'PATCH',
  headers,
  body: JSON.stringify({
    data: {
      type: 'subscriptions',
      id,
      attributes: {
        pause: {
          mode: 'void',  // 'void' = stop billing, 'free' = keep access
          resumes_at: null  // Or specific date
        }
      }
    }
  })
});

// Unpause
await fetch(`${API_URL}/subscriptions/${id}`, {
  method: 'PATCH',
  headers,
  body: JSON.stringify({
    data: {
      type: 'subscriptions',
      id,
      attributes: { pause: null }
    }
  })
});
```

### Q: How do I issue a refund?

Refunds must be done through the Lemon Squeezy dashboard:
1. Go to Orders
2. Find the order
3. Click "Refund"

Listen for `order_refunded` or `subscription_payment_refunded` webhooks to update your database.

### Q: Can customers manage their own subscriptions?

Yes! Use the customer portal URL:

```javascript
// From webhook or API response
const portalUrl = subscription.attributes.urls.customer_portal;

// Redirect or link to this URL
// Customers can:
// - Update payment method
// - View invoices
// - Cancel subscription
```

### Q: How do I apply a discount code?

```javascript
// Option 1: URL parameter
const checkoutUrl = `https://store.lemonsqueezy.com/checkout/buy/123?checkout[discount_code]=SAVE20`;

// Option 2: Pre-apply in API checkout
{
  data: {
    type: 'checkouts',
    attributes: {
      checkout_data: {
        discount_code: 'SAVE20'
      }
    }
  }
}
```

### Q: How do I get the receipt/invoice URL?

```javascript
// From order webhook
const receiptUrl = event.data.attributes.urls.receipt;

// From subscription invoice
const invoiceUrl = invoice.attributes.urls.invoice_url;
```

---

## Getting Help

1. **Official Documentation:** https://docs.lemonsqueezy.com
2. **API Reference:** https://docs.lemonsqueezy.com/api
3. **Discord Community:** https://lemonsqueezy.com/community
4. **Support:** support@lemonsqueezy.com
