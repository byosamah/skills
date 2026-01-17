# Lemon Squeezy + Node.js/Express Implementation Guide

> **Reusable Scripts Available:**
> - [`../scripts/verify-webhook.js`](../scripts/verify-webhook.js) - Webhook signature verification
> - [`../scripts/lemon-squeezy-client.js`](../scripts/lemon-squeezy-client.js) - API client class

Complete backend implementation for Lemon Squeezy with Node.js and Express.

---

## Table of Contents

- [Project Setup](#project-setup)
  - [1. Install Dependencies](#1-install-dependencies)
  - [2. Environment Variables](#2-environment-variables)
  - [3. Project Structure](#3-project-structure)
- [Core Files](#core-files)
  - [Entry Point (src/index.ts)](#entry-point-srcindexts)
  - [Config (src/config/env.ts)](#config-srcconfigenvts)
- [Lemon Squeezy Service](#lemon-squeezy-service-srcserviceslemon-squeezyts)
- [Routes](#routes)
  - [Route Index](#route-index-srcroutesindexts)
  - [Checkout Routes](#checkout-routes-srcroutescheckoutts)
  - [Subscription Routes](#subscription-routes-srcroutessubscriptionts)
  - [Webhook Routes](#webhook-routes-srcrouteswebhooksts)
- [Middleware](#middleware)
  - [Auth Middleware (src/middleware/auth.ts)](#auth-middleware-srcmiddlewareauthts)
- [Database Schema (Prisma)](#database-schema-prisma)
- [License Validation Endpoint](#license-validation-endpoint)
- [Testing with ngrok](#testing-with-ngrok)

Complete backend implementation for Lemon Squeezy with Node.js and Express.

## Project Setup

### 1. Install Dependencies

```bash
npm install express cors dotenv
npm install -D typescript @types/express @types/node ts-node nodemon
```

### 2. Environment Variables

```env
# .env
PORT=3001
NODE_ENV=development

# Lemon Squeezy
LEMON_SQUEEZY_API_KEY=your_api_key_here
LEMON_SQUEEZY_WEBHOOK_SECRET=your_webhook_signing_secret
LEMON_SQUEEZY_STORE_ID=your_store_id

# Your frontend URL (for CORS)
FRONTEND_URL=http://localhost:3000

# Database (example with PostgreSQL)
DATABASE_URL=postgresql://user:password@localhost:5432/myapp
```

### 3. Project Structure

```
src/
├── index.ts                    # App entry point
├── config/
│   └── env.ts                  # Environment config
├── routes/
│   ├── checkout.ts             # Checkout routes
│   ├── subscription.ts         # Subscription routes
│   ├── webhooks.ts             # Webhook handler
│   └── index.ts                # Route aggregator
├── services/
│   └── lemon-squeezy.ts        # Lemon Squeezy API client
├── middleware/
│   ├── auth.ts                 # Authentication
│   └── webhook-verify.ts       # Webhook signature verification
├── db/
│   └── index.ts                # Database client
└── types/
    └── lemon-squeezy.ts        # TypeScript types
```

---

## Core Files

### Entry Point (`src/index.ts`)

```typescript
import express from 'express';
import cors from 'cors';
import { config } from './config/env';
import routes from './routes';

const app = express();

// CORS for frontend
app.use(cors({
  origin: config.frontendUrl,
  credentials: true
}));

// Parse JSON for most routes
app.use(express.json());

// Routes
app.use('/api', routes);

// Health check
app.get('/health', (req, res) => {
  res.json({ status: 'ok' });
});

app.listen(config.port, () => {
  console.log(`Server running on port ${config.port}`);
});
```

### Config (`src/config/env.ts`)

```typescript
import dotenv from 'dotenv';
dotenv.config();

export const config = {
  port: process.env.PORT || 3001,
  nodeEnv: process.env.NODE_ENV || 'development',
  frontendUrl: process.env.FRONTEND_URL || 'http://localhost:3000',

  lemonSqueezy: {
    apiKey: process.env.LEMON_SQUEEZY_API_KEY!,
    webhookSecret: process.env.LEMON_SQUEEZY_WEBHOOK_SECRET!,
    storeId: process.env.LEMON_SQUEEZY_STORE_ID!
  },

  databaseUrl: process.env.DATABASE_URL
};

// Validate required env vars
const required = ['LEMON_SQUEEZY_API_KEY', 'LEMON_SQUEEZY_WEBHOOK_SECRET', 'LEMON_SQUEEZY_STORE_ID'];
for (const key of required) {
  if (!process.env[key]) {
    throw new Error(`Missing required environment variable: ${key}`);
  }
}
```

---

## Lemon Squeezy Service (`src/services/lemon-squeezy.ts`)

```typescript
import { config } from '../config/env';

const BASE_URL = 'https://api.lemonsqueezy.com/v1';

const headers = {
  'Accept': 'application/vnd.api+json',
  'Content-Type': 'application/vnd.api+json',
  'Authorization': `Bearer ${config.lemonSqueezy.apiKey}`
};

export class LemonSqueezyService {
  // ============================================
  // CHECKOUTS
  // ============================================

  static async createCheckout(options: {
    variantId: string;
    email?: string;
    name?: string;
    customData?: Record<string, string>;
    redirectUrl?: string;
  }) {
    const response = await fetch(`${BASE_URL}/checkouts`, {
      method: 'POST',
      headers,
      body: JSON.stringify({
        data: {
          type: 'checkouts',
          attributes: {
            checkout_data: {
              email: options.email,
              name: options.name,
              custom: options.customData
            },
            checkout_options: {
              embed: true,
              media: true,
              logo: true
            },
            product_options: {
              redirect_url: options.redirectUrl,
              receipt_button_text: 'Go to Dashboard',
              receipt_link_url: options.redirectUrl
            }
          },
          relationships: {
            store: {
              data: {
                type: 'stores',
                id: config.lemonSqueezy.storeId
              }
            },
            variant: {
              data: {
                type: 'variants',
                id: options.variantId
              }
            }
          }
        }
      })
    });

    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.errors?.[0]?.detail || 'Failed to create checkout');
    }

    const { data } = await response.json();
    return {
      checkoutId: data.id,
      checkoutUrl: data.attributes.url
    };
  }

  // ============================================
  // SUBSCRIPTIONS
  // ============================================

  static async getSubscription(subscriptionId: string) {
    const response = await fetch(`${BASE_URL}/subscriptions/${subscriptionId}`, {
      headers
    });

    if (!response.ok) {
      throw new Error('Failed to fetch subscription');
    }

    const { data } = await response.json();
    return this.formatSubscription(data);
  }

  static async getSubscriptionByCustomer(customerId: string) {
    const response = await fetch(
      `${BASE_URL}/subscriptions?filter[customer_id]=${customerId}`,
      { headers }
    );

    if (!response.ok) {
      throw new Error('Failed to fetch subscriptions');
    }

    const { data } = await response.json();
    return data.map((sub: any) => this.formatSubscription(sub));
  }

  static async cancelSubscription(subscriptionId: string) {
    const response = await fetch(`${BASE_URL}/subscriptions/${subscriptionId}`, {
      method: 'PATCH',
      headers,
      body: JSON.stringify({
        data: {
          type: 'subscriptions',
          id: subscriptionId,
          attributes: { cancelled: true }
        }
      })
    });

    if (!response.ok) {
      throw new Error('Failed to cancel subscription');
    }

    const { data } = await response.json();
    return this.formatSubscription(data);
  }

  static async resumeSubscription(subscriptionId: string) {
    const response = await fetch(`${BASE_URL}/subscriptions/${subscriptionId}`, {
      method: 'PATCH',
      headers,
      body: JSON.stringify({
        data: {
          type: 'subscriptions',
          id: subscriptionId,
          attributes: { cancelled: false }
        }
      })
    });

    if (!response.ok) {
      throw new Error('Failed to resume subscription');
    }

    const { data } = await response.json();
    return this.formatSubscription(data);
  }

  static async changeSubscriptionPlan(subscriptionId: string, newVariantId: string) {
    const response = await fetch(`${BASE_URL}/subscriptions/${subscriptionId}`, {
      method: 'PATCH',
      headers,
      body: JSON.stringify({
        data: {
          type: 'subscriptions',
          id: subscriptionId,
          attributes: { variant_id: newVariantId }
        }
      })
    });

    if (!response.ok) {
      throw new Error('Failed to change plan');
    }

    const { data } = await response.json();
    return this.formatSubscription(data);
  }

  static async pauseSubscription(subscriptionId: string, mode: 'void' | 'free' = 'void') {
    const response = await fetch(`${BASE_URL}/subscriptions/${subscriptionId}`, {
      method: 'PATCH',
      headers,
      body: JSON.stringify({
        data: {
          type: 'subscriptions',
          id: subscriptionId,
          attributes: {
            pause: { mode, resumes_at: null }
          }
        }
      })
    });

    if (!response.ok) {
      throw new Error('Failed to pause subscription');
    }

    const { data } = await response.json();
    return this.formatSubscription(data);
  }

  static async unpauseSubscription(subscriptionId: string) {
    const response = await fetch(`${BASE_URL}/subscriptions/${subscriptionId}`, {
      method: 'PATCH',
      headers,
      body: JSON.stringify({
        data: {
          type: 'subscriptions',
          id: subscriptionId,
          attributes: { pause: null }
        }
      })
    });

    if (!response.ok) {
      throw new Error('Failed to unpause subscription');
    }

    const { data } = await response.json();
    return this.formatSubscription(data);
  }

  // ============================================
  // LICENSE KEYS
  // ============================================

  static async validateLicenseKey(licenseKey: string, instanceId?: string) {
    const response = await fetch(`${BASE_URL}/licenses/validate`, {
      method: 'POST',
      headers: {
        'Accept': 'application/json',
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        license_key: licenseKey,
        instance_id: instanceId
      })
    });

    const data = await response.json();
    return {
      valid: data.valid,
      error: data.error,
      licenseKey: data.license_key,
      instance: data.instance,
      meta: data.meta
    };
  }

  static async activateLicenseKey(licenseKey: string, instanceName: string) {
    const response = await fetch(`${BASE_URL}/licenses/activate`, {
      method: 'POST',
      headers: {
        'Accept': 'application/json',
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        license_key: licenseKey,
        instance_name: instanceName
      })
    });

    const data = await response.json();
    return {
      activated: data.activated,
      error: data.error,
      instance: data.instance,
      licenseKey: data.license_key
    };
  }

  static async deactivateLicenseKey(licenseKey: string, instanceId: string) {
    const response = await fetch(`${BASE_URL}/licenses/deactivate`, {
      method: 'POST',
      headers: {
        'Accept': 'application/json',
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        license_key: licenseKey,
        instance_id: instanceId
      })
    });

    const data = await response.json();
    return {
      deactivated: data.deactivated,
      error: data.error
    };
  }

  // ============================================
  // PRODUCTS
  // ============================================

  static async getProducts() {
    const response = await fetch(
      `${BASE_URL}/products?filter[store_id]=${config.lemonSqueezy.storeId}`,
      { headers }
    );

    if (!response.ok) {
      throw new Error('Failed to fetch products');
    }

    const { data } = await response.json();
    return data;
  }

  static async getVariants(productId: string) {
    const response = await fetch(
      `${BASE_URL}/variants?filter[product_id]=${productId}`,
      { headers }
    );

    if (!response.ok) {
      throw new Error('Failed to fetch variants');
    }

    const { data } = await response.json();
    return data;
  }

  // ============================================
  // CUSTOMERS
  // ============================================

  static async getCustomerByEmail(email: string) {
    const response = await fetch(
      `${BASE_URL}/customers?filter[email]=${encodeURIComponent(email)}`,
      { headers }
    );

    if (!response.ok) {
      throw new Error('Failed to fetch customer');
    }

    const { data } = await response.json();
    return data[0] || null;
  }

  // ============================================
  // HELPERS
  // ============================================

  private static formatSubscription(data: any) {
    const attrs = data.attributes;
    return {
      id: data.id,
      status: attrs.status,
      productId: attrs.product_id,
      variantId: attrs.variant_id,
      productName: attrs.product_name,
      variantName: attrs.variant_name,
      userEmail: attrs.user_email,
      userName: attrs.user_name,
      cardBrand: attrs.card_brand,
      cardLastFour: attrs.card_last_four,
      trialEndsAt: attrs.trial_ends_at,
      renewsAt: attrs.renews_at,
      endsAt: attrs.ends_at,
      cancelled: attrs.cancelled,
      updatePaymentUrl: attrs.urls?.update_payment_method,
      customerPortalUrl: attrs.urls?.customer_portal
    };
  }
}
```

---

## Routes

### Route Index (`src/routes/index.ts`)

```typescript
import { Router } from 'express';
import checkoutRoutes from './checkout';
import subscriptionRoutes from './subscription';
import webhookRoutes from './webhooks';

const router = Router();

router.use('/checkout', checkoutRoutes);
router.use('/subscription', subscriptionRoutes);
router.use('/webhooks', webhookRoutes);

export default router;
```

### Checkout Routes (`src/routes/checkout.ts`)

```typescript
import { Router, Request, Response } from 'express';
import { LemonSqueezyService } from '../services/lemon-squeezy';
import { authMiddleware } from '../middleware/auth';
import { config } from '../config/env';

const router = Router();

// Create checkout - requires authentication
router.post('/', authMiddleware, async (req: Request, res: Response) => {
  try {
    const { variantId } = req.body;
    const user = (req as any).user;  // From auth middleware

    if (!variantId) {
      return res.status(400).json({ error: 'variantId is required' });
    }

    const checkout = await LemonSqueezyService.createCheckout({
      variantId,
      email: user.email,
      name: user.name,
      customData: {
        user_id: user.id  // Important for webhook matching!
      },
      redirectUrl: `${config.frontendUrl}/dashboard?checkout=success`
    });

    res.json(checkout);

  } catch (error) {
    console.error('Checkout error:', error);
    res.status(500).json({ error: 'Failed to create checkout' });
  }
});

export default router;
```

### Subscription Routes (`src/routes/subscription.ts`)

```typescript
import { Router, Request, Response } from 'express';
import { LemonSqueezyService } from '../services/lemon-squeezy';
import { authMiddleware } from '../middleware/auth';
import { db } from '../db';

const router = Router();

// Get current user's subscription
router.get('/', authMiddleware, async (req: Request, res: Response) => {
  try {
    const user = (req as any).user;

    // Get subscription from your database
    const subscription = await db.subscription.findFirst({
      where: { userId: user.id }
    });

    if (!subscription) {
      return res.status(404).json({ error: 'No subscription found' });
    }

    // Fetch latest from Lemon Squeezy
    const lemonSqueezyData = await LemonSqueezyService.getSubscription(
      subscription.lemonSqueezyId
    );

    res.json(lemonSqueezyData);

  } catch (error) {
    console.error('Get subscription error:', error);
    res.status(500).json({ error: 'Failed to get subscription' });
  }
});

// Update subscription (cancel, resume, change plan)
router.patch('/:id', authMiddleware, async (req: Request, res: Response) => {
  try {
    const { id } = req.params;
    const { action, variantId } = req.body;
    const user = (req as any).user;

    // Verify user owns this subscription
    const subscription = await db.subscription.findFirst({
      where: {
        lemonSqueezyId: id,
        userId: user.id
      }
    });

    if (!subscription) {
      return res.status(404).json({ error: 'Subscription not found' });
    }

    let result;

    switch (action) {
      case 'cancel':
        result = await LemonSqueezyService.cancelSubscription(id);
        break;

      case 'resume':
        result = await LemonSqueezyService.resumeSubscription(id);
        break;

      case 'change_plan':
        if (!variantId) {
          return res.status(400).json({ error: 'variantId required for plan change' });
        }
        result = await LemonSqueezyService.changeSubscriptionPlan(id, variantId);
        break;

      case 'pause':
        result = await LemonSqueezyService.pauseSubscription(id);
        break;

      case 'unpause':
        result = await LemonSqueezyService.unpauseSubscription(id);
        break;

      default:
        return res.status(400).json({ error: 'Invalid action' });
    }

    res.json(result);

  } catch (error) {
    console.error('Update subscription error:', error);
    res.status(500).json({ error: 'Failed to update subscription' });
  }
});

export default router;
```

### Webhook Routes (`src/routes/webhooks.ts`)

```typescript
import { Router, Request, Response } from 'express';
import crypto from 'crypto';
import { config } from '../config/env';
import { db } from '../db';

const router = Router();

// Webhook handler - uses raw body for signature verification
router.post(
  '/lemon-squeezy',
  // Raw body parser for this route only
  require('express').raw({ type: 'application/json' }),
  async (req: Request, res: Response) => {
    try {
      const signature = req.headers['x-signature'] as string;
      const rawBody = req.body.toString();

      // Verify signature
      const secret = config.lemonSqueezy.webhookSecret;
      const hmac = crypto.createHmac('sha256', secret);
      const digest = Buffer.from(hmac.update(rawBody).digest('hex'), 'utf8');
      const sig = Buffer.from(signature || '', 'utf8');

      if (!crypto.timingSafeEqual(digest, sig)) {
        console.error('Invalid webhook signature');
        return res.status(401).json({ error: 'Invalid signature' });
      }

      // Parse verified body
      const event = JSON.parse(rawBody);
      const eventName = event.meta.event_name;

      console.log('Webhook received:', eventName);

      // Return 200 immediately
      res.status(200).json({ received: true });

      // Process asynchronously
      await processWebhookEvent(event);

    } catch (error) {
      console.error('Webhook error:', error);
      res.status(500).json({ error: 'Webhook processing failed' });
    }
  }
);

async function processWebhookEvent(event: any) {
  const eventName = event.meta.event_name;
  const customData = event.meta.custom_data;

  switch (eventName) {
    case 'subscription_created':
      await handleSubscriptionCreated(event, customData);
      break;

    case 'subscription_updated':
      await handleSubscriptionUpdated(event);
      break;

    case 'subscription_cancelled':
      await handleSubscriptionCancelled(event);
      break;

    case 'subscription_resumed':
      await handleSubscriptionResumed(event);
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
      await handleOrderCreated(event, customData);
      break;

    case 'order_refunded':
      await handleOrderRefunded(event);
      break;

    case 'license_key_created':
      await handleLicenseCreated(event, customData);
      break;

    default:
      console.log('Unhandled webhook event:', eventName);
  }
}

// ============================================
// SUBSCRIPTION HANDLERS
// ============================================

async function handleSubscriptionCreated(event: any, customData: any) {
  const subscription = event.data.attributes;
  const userId = customData?.user_id;

  if (!userId) {
    console.error('No user_id in subscription webhook custom data');
    return;
  }

  // Create subscription record
  await db.subscription.create({
    data: {
      userId: userId,
      lemonSqueezyId: event.data.id,
      customerId: subscription.customer_id.toString(),
      status: subscription.status,
      productId: subscription.product_id.toString(),
      variantId: subscription.variant_id.toString(),
      renewsAt: subscription.renews_at ? new Date(subscription.renews_at) : null,
      trialEndsAt: subscription.trial_ends_at ? new Date(subscription.trial_ends_at) : null
    }
  });

  // Grant premium access
  await db.user.update({
    where: { id: userId },
    data: { isPremium: true }
  });

  console.log('Subscription created for user:', userId);
}

async function handleSubscriptionUpdated(event: any) {
  const subscription = event.data.attributes;

  await db.subscription.update({
    where: { lemonSqueezyId: event.data.id },
    data: {
      status: subscription.status,
      variantId: subscription.variant_id.toString(),
      renewsAt: subscription.renews_at ? new Date(subscription.renews_at) : null,
      endsAt: subscription.ends_at ? new Date(subscription.ends_at) : null
    }
  });

  console.log('Subscription updated:', event.data.id);
}

async function handleSubscriptionCancelled(event: any) {
  const subscription = event.data.attributes;

  await db.subscription.update({
    where: { lemonSqueezyId: event.data.id },
    data: {
      status: 'cancelled',
      endsAt: new Date(subscription.ends_at)
    }
  });

  // Note: User still has access until ends_at!
  console.log('Subscription cancelled, ends at:', subscription.ends_at);
}

async function handleSubscriptionResumed(event: any) {
  const subscription = event.data.attributes;

  await db.subscription.update({
    where: { lemonSqueezyId: event.data.id },
    data: {
      status: subscription.status,
      endsAt: null
    }
  });

  console.log('Subscription resumed:', event.data.id);
}

async function handleSubscriptionExpired(event: any) {
  const sub = await db.subscription.findUnique({
    where: { lemonSqueezyId: event.data.id }
  });

  if (!sub) {
    console.error('Subscription not found for expiry:', event.data.id);
    return;
  }

  // Update subscription status
  await db.subscription.update({
    where: { lemonSqueezyId: event.data.id },
    data: { status: 'expired' }
  });

  // Revoke premium access
  await db.user.update({
    where: { id: sub.userId },
    data: { isPremium: false }
  });

  console.log('Subscription expired for user:', sub.userId);
}

async function handlePaymentSuccess(event: any) {
  const invoice = event.data.attributes;

  await db.subscription.update({
    where: { lemonSqueezyId: invoice.subscription_id.toString() },
    data: { status: 'active' }
  });

  console.log('Payment successful for subscription:', invoice.subscription_id);
}

async function handlePaymentFailed(event: any) {
  const invoice = event.data.attributes;

  await db.subscription.update({
    where: { lemonSqueezyId: invoice.subscription_id.toString() },
    data: { status: 'past_due' }
  });

  // TODO: Send email notification
  console.log('Payment failed for subscription:', invoice.subscription_id);
}

// ============================================
// ORDER HANDLERS
// ============================================

async function handleOrderCreated(event: any, customData: any) {
  const order = event.data.attributes;
  const userId = customData?.user_id;

  if (!userId) {
    console.error('No user_id in order webhook custom data');
    return;
  }

  // Record the purchase
  await db.purchase.create({
    data: {
      userId: userId,
      lemonSqueezyOrderId: event.data.id,
      productId: order.first_order_item.product_id.toString(),
      productName: order.first_order_item.product_name,
      total: order.total,
      currency: order.currency,
      status: order.status
    }
  });

  console.log('Order created for user:', userId);
}

async function handleOrderRefunded(event: any) {
  const order = event.data.attributes;

  await db.purchase.update({
    where: { lemonSqueezyOrderId: event.data.id },
    data: { status: 'refunded' }
  });

  // TODO: Revoke access if needed
  console.log('Order refunded:', event.data.id);
}

// ============================================
// LICENSE HANDLERS
// ============================================

async function handleLicenseCreated(event: any, customData: any) {
  const license = event.data.attributes;
  const userId = customData?.user_id;

  if (!userId) {
    console.error('No user_id in license webhook custom data');
    return;
  }

  // Store license
  await db.license.create({
    data: {
      userId: userId,
      lemonSqueezyId: event.data.id,
      key: license.key,
      productId: license.product_id.toString(),
      orderId: license.order_id.toString(),
      activationLimit: license.activation_limit,
      activationCount: license.instances_count,
      status: license.status,
      expiresAt: license.expires_at ? new Date(license.expires_at) : null
    }
  });

  // TODO: Send email with license key
  console.log('License created for user:', userId);
}

export default router;
```

---

## Middleware

### Auth Middleware (`src/middleware/auth.ts`)

```typescript
import { Request, Response, NextFunction } from 'express';
import jwt from 'jsonwebtoken';
import { config } from '../config/env';
import { db } from '../db';

export async function authMiddleware(
  req: Request,
  res: Response,
  next: NextFunction
) {
  try {
    const authHeader = req.headers.authorization;

    if (!authHeader || !authHeader.startsWith('Bearer ')) {
      return res.status(401).json({ error: 'No token provided' });
    }

    const token = authHeader.substring(7);

    // Verify JWT token
    const decoded = jwt.verify(token, config.jwtSecret) as { userId: string };

    // Get user from database
    const user = await db.user.findUnique({
      where: { id: decoded.userId }
    });

    if (!user) {
      return res.status(401).json({ error: 'User not found' });
    }

    // Attach user to request
    (req as any).user = user;

    next();
  } catch (error) {
    return res.status(401).json({ error: 'Invalid token' });
  }
}

// Optional: Premium-only middleware
export async function premiumMiddleware(
  req: Request,
  res: Response,
  next: NextFunction
) {
  const user = (req as any).user;

  if (!user?.isPremium) {
    return res.status(403).json({ error: 'Premium subscription required' });
  }

  next();
}
```

---

## Database Schema (Prisma)

```prisma
// prisma/schema.prisma

model User {
  id            String         @id @default(uuid())
  email         String         @unique
  name          String?
  password      String         // Hashed
  isPremium     Boolean        @default(false)
  subscriptions Subscription[]
  purchases     Purchase[]
  licenses      License[]
  createdAt     DateTime       @default(now())
  updatedAt     DateTime       @updatedAt
}

model Subscription {
  id             String    @id @default(uuid())
  userId         String
  user           User      @relation(fields: [userId], references: [id])
  lemonSqueezyId String    @unique
  customerId     String
  status         String    // active, cancelled, expired, past_due, paused
  productId      String
  variantId      String
  renewsAt       DateTime?
  endsAt         DateTime?
  trialEndsAt    DateTime?
  createdAt      DateTime  @default(now())
  updatedAt      DateTime  @updatedAt

  @@index([userId])
  @@index([lemonSqueezyId])
}

model Purchase {
  id                  String   @id @default(uuid())
  userId              String
  user                User     @relation(fields: [userId], references: [id])
  lemonSqueezyOrderId String   @unique
  productId           String
  productName         String
  total               Int      // In cents
  currency            String
  status              String   // paid, refunded
  createdAt           DateTime @default(now())

  @@index([userId])
}

model License {
  id              String    @id @default(uuid())
  userId          String
  user            User      @relation(fields: [userId], references: [id])
  lemonSqueezyId  String    @unique
  key             String    @unique
  productId       String
  orderId         String
  activationLimit Int
  activationCount Int       @default(0)
  status          String    // active, inactive, expired, disabled
  expiresAt       DateTime?
  createdAt       DateTime  @default(now())

  @@index([userId])
  @@index([key])
}
```

---

## License Validation Endpoint

For software products with license keys:

```typescript
// routes/license.ts
import { Router, Request, Response } from 'express';
import { LemonSqueezyService } from '../services/lemon-squeezy';
import { db } from '../db';

const router = Router();

// Public endpoint - no auth required
router.post('/validate', async (req: Request, res: Response) => {
  try {
    const { licenseKey, instanceId } = req.body;

    if (!licenseKey) {
      return res.status(400).json({
        valid: false,
        error: 'License key required'
      });
    }

    // Validate with Lemon Squeezy
    const result = await LemonSqueezyService.validateLicenseKey(licenseKey, instanceId);

    res.json(result);

  } catch (error) {
    console.error('License validation error:', error);
    res.status(500).json({
      valid: false,
      error: 'Validation failed'
    });
  }
});

// Activate license
router.post('/activate', async (req: Request, res: Response) => {
  try {
    const { licenseKey, instanceName } = req.body;

    if (!licenseKey || !instanceName) {
      return res.status(400).json({
        activated: false,
        error: 'License key and instance name required'
      });
    }

    const result = await LemonSqueezyService.activateLicenseKey(licenseKey, instanceName);

    // Update local record
    if (result.activated) {
      await db.license.update({
        where: { key: licenseKey },
        data: {
          activationCount: { increment: 1 }
        }
      });
    }

    res.json(result);

  } catch (error) {
    console.error('License activation error:', error);
    res.status(500).json({
      activated: false,
      error: 'Activation failed'
    });
  }
});

// Deactivate license
router.post('/deactivate', async (req: Request, res: Response) => {
  try {
    const { licenseKey, instanceId } = req.body;

    if (!licenseKey || !instanceId) {
      return res.status(400).json({
        deactivated: false,
        error: 'License key and instance ID required'
      });
    }

    const result = await LemonSqueezyService.deactivateLicenseKey(licenseKey, instanceId);

    // Update local record
    if (result.deactivated) {
      await db.license.update({
        where: { key: licenseKey },
        data: {
          activationCount: { decrement: 1 }
        }
      });
    }

    res.json(result);

  } catch (error) {
    console.error('License deactivation error:', error);
    res.status(500).json({
      deactivated: false,
      error: 'Deactivation failed'
    });
  }
});

export default router;
```

---

## Testing with ngrok

```bash
# 1. Start your server
npm run dev

# 2. Start ngrok
ngrok http 3001

# 3. Add webhook URL in Lemon Squeezy dashboard:
#    https://abc123.ngrok.io/api/webhooks/lemon-squeezy

# 4. Test with "Send test webhook" button
```
