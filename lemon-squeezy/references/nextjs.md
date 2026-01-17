# Lemon Squeezy + Next.js Implementation Guide

> **Reusable Scripts Available:**
> - [`../scripts/verify-webhook.js`](../scripts/verify-webhook.js) - Webhook signature verification
> - [`../scripts/lemon-squeezy-client.js`](../scripts/lemon-squeezy-client.js) - API client class

Complete guide to implementing Lemon Squeezy in a Next.js application (App Router).

---

## Table of Contents

- [Project Setup](#project-setup)
  - [1. Environment Variables](#1-environment-variables)
  - [2. Recommended Folder Structure](#2-recommended-folder-structure)
- [API Routes](#api-routes)
  - [1. Create Checkout](#1-create-checkout-apilemon-squeezycheckoutroutets)
  - [2. Webhook Handler](#2-webhook-handler-apilemon-squeezywebhookroutets)
  - [3. Subscription Management](#3-subscription-management-apilemon-squeezysubscriptionidroutets)
- [React Components](#react-components)
  - [1. Checkout Button](#1-checkout-button-componentscheckout-buttontsx)
  - [2. Pricing Card](#2-pricing-card-componentspricing-cardtsx)
  - [3. Pricing Page](#3-pricing-page-apppricingpagetsx)
  - [4. Subscription Status](#4-subscription-status-componentssubscription-statustsx)
- [Database Schema (Prisma)](#database-schema-prisma)
- [Middleware for Protected Routes](#middleware-for-protected-routes)
  - [Option 1: Using next-auth middleware](#option-1-using-next-auth-middleware)
  - [Option 2: Custom subscription check](#option-2-custom-subscription-check)
- [Lemon.js for Checkout Overlay](#lemonjs-for-checkout-overlay)
- [Testing Checklist](#testing-checklist)

Complete guide to implementing Lemon Squeezy in a Next.js application (App Router).

## Project Setup

### 1. Environment Variables

Create `.env.local`:

```env
# Lemon Squeezy
LEMON_SQUEEZY_API_KEY=your_api_key_here
LEMON_SQUEEZY_WEBHOOK_SECRET=your_webhook_signing_secret
LEMON_SQUEEZY_STORE_ID=your_store_id

# Product Variant IDs (from Lemon Squeezy dashboard)
NEXT_PUBLIC_LEMON_SQUEEZY_VARIANT_MONTHLY=123456
NEXT_PUBLIC_LEMON_SQUEEZY_VARIANT_YEARLY=123457

# Your app URL
NEXT_PUBLIC_APP_URL=http://localhost:3000
```

### 2. Recommended Folder Structure

```
app/
├── api/
│   └── lemon-squeezy/
│       ├── checkout/
│       │   └── route.ts        # Create checkout
│       ├── webhook/
│       │   └── route.ts        # Handle webhooks
│       └── subscription/
│           └── [id]/
│               └── route.ts    # Manage subscription
├── pricing/
│   └── page.tsx               # Pricing page
├── dashboard/
│   └── page.tsx               # Protected dashboard
└── components/
    ├── pricing-card.tsx       # Pricing card component
    ├── checkout-button.tsx    # Checkout button
    └── subscription-status.tsx # Show subscription status

lib/
├── lemon-squeezy.ts           # API client
└── db.ts                      # Database helpers
```

---

## API Routes

### 1. Create Checkout (`app/api/lemon-squeezy/checkout/route.ts`)

```typescript
import { NextRequest, NextResponse } from 'next/server';
import { getServerSession } from 'next-auth';  // or your auth
import { authOptions } from '@/lib/auth';

export async function POST(request: NextRequest) {
  try {
    // Get authenticated user
    const session = await getServerSession(authOptions);
    if (!session?.user) {
      return NextResponse.json(
        { error: 'Unauthorized' },
        { status: 401 }
      );
    }

    // Get variant ID from request
    const { variantId } = await request.json();
    if (!variantId) {
      return NextResponse.json(
        { error: 'Variant ID required' },
        { status: 400 }
      );
    }

    // Create checkout via Lemon Squeezy API
    const response = await fetch(
      'https://api.lemonsqueezy.com/v1/checkouts',
      {
        method: 'POST',
        headers: {
          'Accept': 'application/vnd.api+json',
          'Content-Type': 'application/vnd.api+json',
          'Authorization': `Bearer ${process.env.LEMON_SQUEEZY_API_KEY}`
        },
        body: JSON.stringify({
          data: {
            type: 'checkouts',
            attributes: {
              checkout_data: {
                email: session.user.email,
                name: session.user.name,
                custom: {
                  user_id: session.user.id  // Your internal user ID
                }
              },
              checkout_options: {
                embed: true,
                media: true,
                logo: true
              },
              product_options: {
                redirect_url: `${process.env.NEXT_PUBLIC_APP_URL}/dashboard?checkout=success`,
                receipt_button_text: 'Go to Dashboard',
                receipt_link_url: `${process.env.NEXT_PUBLIC_APP_URL}/dashboard`
              }
            },
            relationships: {
              store: {
                data: {
                  type: 'stores',
                  id: process.env.LEMON_SQUEEZY_STORE_ID
                }
              },
              variant: {
                data: {
                  type: 'variants',
                  id: String(variantId)
                }
              }
            }
          }
        })
      }
    );

    if (!response.ok) {
      const error = await response.json();
      console.error('Lemon Squeezy API error:', error);
      return NextResponse.json(
        { error: 'Failed to create checkout' },
        { status: 500 }
      );
    }

    const { data } = await response.json();

    return NextResponse.json({
      checkoutUrl: data.attributes.url
    });

  } catch (error) {
    console.error('Checkout error:', error);
    return NextResponse.json(
      { error: 'Internal server error' },
      { status: 500 }
    );
  }
}
```

### 2. Webhook Handler (`app/api/lemon-squeezy/webhook/route.ts`)

```typescript
import crypto from 'crypto';
import { NextRequest, NextResponse } from 'next/server';
import { prisma } from '@/lib/prisma';  // or your database client

export async function POST(request: NextRequest) {
  try {
    // Get raw body for signature verification
    const rawBody = await request.text();
    const signature = request.headers.get('x-signature');

    // Verify webhook signature
    const secret = process.env.LEMON_SQUEEZY_WEBHOOK_SECRET!;
    const hmac = crypto.createHmac('sha256', secret);
    const digest = Buffer.from(hmac.update(rawBody).digest('hex'), 'utf8');
    const sig = Buffer.from(signature || '', 'utf8');

    if (!crypto.timingSafeEqual(digest, sig)) {
      console.error('Invalid webhook signature');
      return NextResponse.json(
        { error: 'Invalid signature' },
        { status: 401 }
      );
    }

    // Parse the verified body
    const event = JSON.parse(rawBody);
    const eventName = event.meta.event_name;

    console.log('Received webhook:', eventName);

    // Handle different event types
    switch (eventName) {
      case 'subscription_created':
        await handleSubscriptionCreated(event);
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
        await handleOrderCreated(event);
        break;

      default:
        console.log('Unhandled event:', eventName);
    }

    return NextResponse.json({ received: true });

  } catch (error) {
    console.error('Webhook error:', error);
    return NextResponse.json(
      { error: 'Webhook processing failed' },
      { status: 500 }
    );
  }
}

// Handler: New subscription created
async function handleSubscriptionCreated(event: any) {
  const subscription = event.data.attributes;
  const customData = event.meta.custom_data;
  const userId = customData?.user_id;

  if (!userId) {
    console.error('No user_id in custom data');
    return;
  }

  // Create or update subscription record
  await prisma.subscription.upsert({
    where: { lemonSqueezyId: event.data.id },
    update: {
      status: subscription.status,
      variantId: subscription.variant_id.toString(),
      renewsAt: new Date(subscription.renews_at),
    },
    create: {
      userId: userId,
      lemonSqueezyId: event.data.id,
      customerId: subscription.customer_id.toString(),
      status: subscription.status,
      productId: subscription.product_id.toString(),
      variantId: subscription.variant_id.toString(),
      currentPeriodEnd: new Date(subscription.renews_at),
      renewsAt: new Date(subscription.renews_at),
    }
  });

  // Update user to premium
  await prisma.user.update({
    where: { id: userId },
    data: { isPremium: true }
  });

  console.log('Subscription created for user:', userId);
}

// Handler: Subscription updated (plan change, etc.)
async function handleSubscriptionUpdated(event: any) {
  const subscription = event.data.attributes;

  await prisma.subscription.update({
    where: { lemonSqueezyId: event.data.id },
    data: {
      status: subscription.status,
      variantId: subscription.variant_id.toString(),
      renewsAt: subscription.renews_at ? new Date(subscription.renews_at) : null,
      endsAt: subscription.ends_at ? new Date(subscription.ends_at) : null,
    }
  });

  console.log('Subscription updated:', event.data.id);
}

// Handler: User cancelled (but still has access until ends_at)
async function handleSubscriptionCancelled(event: any) {
  const subscription = event.data.attributes;

  await prisma.subscription.update({
    where: { lemonSqueezyId: event.data.id },
    data: {
      status: 'cancelled',
      endsAt: new Date(subscription.ends_at)
    }
  });

  console.log('Subscription cancelled (ends at', subscription.ends_at, ')');
}

// Handler: User resumed cancelled subscription
async function handleSubscriptionResumed(event: any) {
  const subscription = event.data.attributes;

  await prisma.subscription.update({
    where: { lemonSqueezyId: event.data.id },
    data: {
      status: subscription.status,
      endsAt: null
    }
  });

  console.log('Subscription resumed:', event.data.id);
}

// Handler: Subscription fully expired - revoke access
async function handleSubscriptionExpired(event: any) {
  const sub = await prisma.subscription.findUnique({
    where: { lemonSqueezyId: event.data.id }
  });

  if (sub) {
    await prisma.subscription.update({
      where: { lemonSqueezyId: event.data.id },
      data: { status: 'expired' }
    });

    await prisma.user.update({
      where: { id: sub.userId },
      data: { isPremium: false }
    });

    console.log('Subscription expired for user:', sub.userId);
  }
}

// Handler: Renewal payment successful
async function handlePaymentSuccess(event: any) {
  const invoice = event.data.attributes;

  await prisma.subscription.update({
    where: { lemonSqueezyId: invoice.subscription_id.toString() },
    data: {
      status: 'active',
      renewsAt: new Date(Date.now() + 30 * 24 * 60 * 60 * 1000)  // +30 days
    }
  });

  console.log('Payment successful for subscription:', invoice.subscription_id);
}

// Handler: Payment failed
async function handlePaymentFailed(event: any) {
  const invoice = event.data.attributes;

  await prisma.subscription.update({
    where: { lemonSqueezyId: invoice.subscription_id.toString() },
    data: { status: 'past_due' }
  });

  // TODO: Send payment reminder email
  console.log('Payment failed for subscription:', invoice.subscription_id);
}

// Handler: One-time purchase completed
async function handleOrderCreated(event: any) {
  const order = event.data.attributes;
  const customData = event.meta.custom_data;
  const userId = customData?.user_id;

  if (!userId) {
    console.error('No user_id in order custom data');
    return;
  }

  // Record the purchase
  await prisma.purchase.create({
    data: {
      userId: userId,
      lemonSqueezyOrderId: event.data.id,
      productId: order.first_order_item.product_id.toString(),
      total: order.total,
      currency: order.currency,
      status: order.status,
    }
  });

  console.log('Order created for user:', userId);
}
```

### 3. Subscription Management (`app/api/lemon-squeezy/subscription/[id]/route.ts`)

```typescript
import { NextRequest, NextResponse } from 'next/server';
import { getServerSession } from 'next-auth';
import { authOptions } from '@/lib/auth';
import { prisma } from '@/lib/prisma';

const headers = {
  'Accept': 'application/vnd.api+json',
  'Content-Type': 'application/vnd.api+json',
  'Authorization': `Bearer ${process.env.LEMON_SQUEEZY_API_KEY}`
};

// GET - Get subscription details
export async function GET(
  request: NextRequest,
  { params }: { params: { id: string } }
) {
  const session = await getServerSession(authOptions);
  if (!session?.user) {
    return NextResponse.json({ error: 'Unauthorized' }, { status: 401 });
  }

  // Verify user owns this subscription
  const subscription = await prisma.subscription.findFirst({
    where: {
      lemonSqueezyId: params.id,
      userId: session.user.id
    }
  });

  if (!subscription) {
    return NextResponse.json({ error: 'Not found' }, { status: 404 });
  }

  // Fetch latest from Lemon Squeezy
  const response = await fetch(
    `https://api.lemonsqueezy.com/v1/subscriptions/${params.id}`,
    { headers }
  );

  const { data } = await response.json();

  return NextResponse.json({
    id: data.id,
    status: data.attributes.status,
    productName: data.attributes.product_name,
    variantName: data.attributes.variant_name,
    renewsAt: data.attributes.renews_at,
    endsAt: data.attributes.ends_at,
    cardBrand: data.attributes.card_brand,
    cardLastFour: data.attributes.card_last_four,
    updatePaymentUrl: data.attributes.urls.update_payment_method,
    customerPortalUrl: data.attributes.urls.customer_portal
  });
}

// PATCH - Update subscription (cancel, resume, change plan)
export async function PATCH(
  request: NextRequest,
  { params }: { params: { id: string } }
) {
  const session = await getServerSession(authOptions);
  if (!session?.user) {
    return NextResponse.json({ error: 'Unauthorized' }, { status: 401 });
  }

  // Verify user owns this subscription
  const subscription = await prisma.subscription.findFirst({
    where: {
      lemonSqueezyId: params.id,
      userId: session.user.id
    }
  });

  if (!subscription) {
    return NextResponse.json({ error: 'Not found' }, { status: 404 });
  }

  const { action, variantId } = await request.json();

  let attributes: any = {};

  switch (action) {
    case 'cancel':
      attributes.cancelled = true;
      break;

    case 'resume':
      attributes.cancelled = false;
      break;

    case 'change_plan':
      if (!variantId) {
        return NextResponse.json(
          { error: 'variantId required for plan change' },
          { status: 400 }
        );
      }
      attributes.variant_id = variantId;
      break;

    default:
      return NextResponse.json(
        { error: 'Invalid action' },
        { status: 400 }
      );
  }

  const response = await fetch(
    `https://api.lemonsqueezy.com/v1/subscriptions/${params.id}`,
    {
      method: 'PATCH',
      headers,
      body: JSON.stringify({
        data: {
          type: 'subscriptions',
          id: params.id,
          attributes
        }
      })
    }
  );

  if (!response.ok) {
    const error = await response.json();
    return NextResponse.json(
      { error: 'Failed to update subscription' },
      { status: 500 }
    );
  }

  const { data } = await response.json();

  return NextResponse.json({
    success: true,
    status: data.attributes.status,
    endsAt: data.attributes.ends_at
  });
}
```

---

## React Components

### 1. Checkout Button (`components/checkout-button.tsx`)

```tsx
'use client';

import { useState } from 'react';
import { Button } from '@/components/ui/button';

interface CheckoutButtonProps {
  variantId: string;
  children: React.ReactNode;
}

export function CheckoutButton({ variantId, children }: CheckoutButtonProps) {
  const [loading, setLoading] = useState(false);

  const handleCheckout = async () => {
    setLoading(true);

    try {
      const response = await fetch('/api/lemon-squeezy/checkout', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ variantId })
      });

      const data = await response.json();

      if (data.checkoutUrl) {
        // Option 1: Redirect to checkout
        window.location.href = data.checkoutUrl;

        // Option 2: Open overlay (requires Lemon.js)
        // window.LemonSqueezy.Url.Open(data.checkoutUrl);
      } else {
        console.error('No checkout URL received');
      }
    } catch (error) {
      console.error('Checkout error:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <Button onClick={handleCheckout} disabled={loading}>
      {loading ? 'Loading...' : children}
    </Button>
  );
}
```

### 2. Pricing Card (`components/pricing-card.tsx`)

```tsx
'use client';

import { CheckoutButton } from './checkout-button';
import { Card, CardContent, CardDescription, CardFooter, CardHeader, CardTitle } from '@/components/ui/card';

interface PricingCardProps {
  name: string;
  price: string;
  description: string;
  features: string[];
  variantId: string;
  popular?: boolean;
}

export function PricingCard({
  name,
  price,
  description,
  features,
  variantId,
  popular
}: PricingCardProps) {
  return (
    <Card className={popular ? 'border-primary' : ''}>
      {popular && (
        <div className="absolute -top-3 left-1/2 -translate-x-1/2">
          <span className="bg-primary text-primary-foreground px-3 py-1 text-sm rounded-full">
            Most Popular
          </span>
        </div>
      )}
      <CardHeader>
        <CardTitle>{name}</CardTitle>
        <CardDescription>{description}</CardDescription>
        <div className="text-3xl font-bold">{price}</div>
      </CardHeader>
      <CardContent>
        <ul className="space-y-2">
          {features.map((feature, i) => (
            <li key={i} className="flex items-center gap-2">
              <span className="text-green-500">✓</span>
              {feature}
            </li>
          ))}
        </ul>
      </CardContent>
      <CardFooter>
        <CheckoutButton variantId={variantId}>
          Get Started
        </CheckoutButton>
      </CardFooter>
    </Card>
  );
}
```

### 3. Pricing Page (`app/pricing/page.tsx`)

```tsx
import { PricingCard } from '@/components/pricing-card';

export default function PricingPage() {
  const plans = [
    {
      name: 'Monthly',
      price: '$9/mo',
      description: 'Perfect for getting started',
      features: [
        'All features included',
        'Priority support',
        'Cancel anytime'
      ],
      variantId: process.env.NEXT_PUBLIC_LEMON_SQUEEZY_VARIANT_MONTHLY!
    },
    {
      name: 'Yearly',
      price: '$90/yr',
      description: 'Save 25% with annual billing',
      features: [
        'All features included',
        'Priority support',
        '2 months free',
        'Cancel anytime'
      ],
      variantId: process.env.NEXT_PUBLIC_LEMON_SQUEEZY_VARIANT_YEARLY!,
      popular: true
    }
  ];

  return (
    <div className="container py-12">
      <h1 className="text-4xl font-bold text-center mb-8">
        Simple, transparent pricing
      </h1>
      <div className="grid md:grid-cols-2 gap-8 max-w-3xl mx-auto">
        {plans.map((plan) => (
          <PricingCard key={plan.name} {...plan} />
        ))}
      </div>
    </div>
  );
}
```

### 4. Subscription Status (`components/subscription-status.tsx`)

```tsx
'use client';

import { useEffect, useState } from 'react';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';

interface Subscription {
  id: string;
  status: string;
  productName: string;
  variantName: string;
  renewsAt: string;
  endsAt: string | null;
  cardBrand: string;
  cardLastFour: string;
  updatePaymentUrl: string;
  customerPortalUrl: string;
}

export function SubscriptionStatus({ subscriptionId }: { subscriptionId: string }) {
  const [subscription, setSubscription] = useState<Subscription | null>(null);
  const [loading, setLoading] = useState(true);
  const [actionLoading, setActionLoading] = useState(false);

  useEffect(() => {
    fetchSubscription();
  }, [subscriptionId]);

  const fetchSubscription = async () => {
    const response = await fetch(`/api/lemon-squeezy/subscription/${subscriptionId}`);
    const data = await response.json();
    setSubscription(data);
    setLoading(false);
  };

  const handleAction = async (action: 'cancel' | 'resume') => {
    setActionLoading(true);
    await fetch(`/api/lemon-squeezy/subscription/${subscriptionId}`, {
      method: 'PATCH',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ action })
    });
    await fetchSubscription();
    setActionLoading(false);
  };

  if (loading) return <div>Loading...</div>;
  if (!subscription) return <div>No subscription found</div>;

  const statusColors: Record<string, string> = {
    active: 'bg-green-100 text-green-800',
    cancelled: 'bg-yellow-100 text-yellow-800',
    expired: 'bg-red-100 text-red-800',
    past_due: 'bg-orange-100 text-orange-800'
  };

  return (
    <Card>
      <CardHeader>
        <CardTitle className="flex items-center justify-between">
          <span>{subscription.productName}</span>
          <span className={`px-2 py-1 text-sm rounded ${statusColors[subscription.status] || 'bg-gray-100'}`}>
            {subscription.status}
          </span>
        </CardTitle>
      </CardHeader>
      <CardContent className="space-y-4">
        <div>
          <p className="text-sm text-muted-foreground">Plan</p>
          <p className="font-medium">{subscription.variantName}</p>
        </div>

        {subscription.renewsAt && (
          <div>
            <p className="text-sm text-muted-foreground">Renews on</p>
            <p className="font-medium">
              {new Date(subscription.renewsAt).toLocaleDateString()}
            </p>
          </div>
        )}

        {subscription.endsAt && (
          <div>
            <p className="text-sm text-muted-foreground">Access until</p>
            <p className="font-medium text-yellow-600">
              {new Date(subscription.endsAt).toLocaleDateString()}
            </p>
          </div>
        )}

        <div>
          <p className="text-sm text-muted-foreground">Payment method</p>
          <p className="font-medium capitalize">
            {subscription.cardBrand} •••• {subscription.cardLastFour}
          </p>
        </div>

        <div className="flex gap-2 pt-4">
          {subscription.status === 'active' && (
            <Button
              variant="destructive"
              onClick={() => handleAction('cancel')}
              disabled={actionLoading}
            >
              Cancel Subscription
            </Button>
          )}

          {subscription.status === 'cancelled' && (
            <Button
              onClick={() => handleAction('resume')}
              disabled={actionLoading}
            >
              Resume Subscription
            </Button>
          )}

          <Button
            variant="outline"
            onClick={() => window.open(subscription.updatePaymentUrl, '_blank')}
          >
            Update Payment
          </Button>

          <Button
            variant="outline"
            onClick={() => window.open(subscription.customerPortalUrl, '_blank')}
          >
            Customer Portal
          </Button>
        </div>
      </CardContent>
    </Card>
  );
}
```

---

## Database Schema (Prisma)

```prisma
// prisma/schema.prisma

model User {
  id            String         @id @default(cuid())
  email         String         @unique
  name          String?
  isPremium     Boolean        @default(false)
  subscriptions Subscription[]
  purchases     Purchase[]
  createdAt     DateTime       @default(now())
  updatedAt     DateTime       @updatedAt
}

model Subscription {
  id               String    @id @default(cuid())
  userId           String
  user             User      @relation(fields: [userId], references: [id])
  lemonSqueezyId   String    @unique
  customerId       String
  status           String    // active, cancelled, expired, past_due
  productId        String
  variantId        String
  currentPeriodEnd DateTime?
  renewsAt         DateTime?
  endsAt           DateTime?
  createdAt        DateTime  @default(now())
  updatedAt        DateTime  @updatedAt

  @@index([userId])
  @@index([lemonSqueezyId])
}

model Purchase {
  id                  String   @id @default(cuid())
  userId              String
  user                User     @relation(fields: [userId], references: [id])
  lemonSqueezyOrderId String   @unique
  productId           String
  total               Int
  currency            String
  status              String
  createdAt           DateTime @default(now())

  @@index([userId])
}
```

---

## Middleware for Protected Routes

### Option 1: Using next-auth middleware

```typescript
// middleware.ts
import { withAuth } from 'next-auth/middleware';

export default withAuth({
  callbacks: {
    authorized: ({ token }) => !!token
  }
});

export const config = {
  matcher: ['/dashboard/:path*', '/settings/:path*']
};
```

### Option 2: Custom subscription check

```typescript
// middleware.ts
import { NextResponse } from 'next/server';
import type { NextRequest } from 'next/server';
import { getToken } from 'next-auth/jwt';

export async function middleware(request: NextRequest) {
  const token = await getToken({ req: request });

  // Protected routes that require authentication
  const protectedPaths = ['/dashboard', '/settings'];
  const isProtectedPath = protectedPaths.some(path =>
    request.nextUrl.pathname.startsWith(path)
  );

  if (isProtectedPath && !token) {
    return NextResponse.redirect(new URL('/login', request.url));
  }

  // Premium routes that require active subscription
  const premiumPaths = ['/dashboard/premium', '/features'];
  const isPremiumPath = premiumPaths.some(path =>
    request.nextUrl.pathname.startsWith(path)
  );

  if (isPremiumPath && !token?.isPremium) {
    return NextResponse.redirect(new URL('/pricing', request.url));
  }

  return NextResponse.next();
}

export const config = {
  matcher: ['/dashboard/:path*', '/settings/:path*', '/features/:path*']
};
```

---

## Lemon.js for Checkout Overlay

### Add to your layout

```tsx
// app/layout.tsx
export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html>
      <head>
        {/* Add Lemon.js for checkout overlay */}
        <script src="https://assets.lemonsqueezy.com/lemon.js" defer></script>
      </head>
      <body>{children}</body>
    </html>
  );
}
```

### Use overlay in checkout button

```tsx
// components/checkout-button.tsx
const handleCheckout = async () => {
  const response = await fetch('/api/lemon-squeezy/checkout', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ variantId })
  });

  const data = await response.json();

  if (data.checkoutUrl) {
    // Open as overlay instead of redirect
    (window as any).LemonSqueezy.Url.Open(data.checkoutUrl);
  }
};
```

---

## Testing Checklist

- [ ] Create test API key in Lemon Squeezy
- [ ] Set up ngrok for local webhook testing
- [ ] Test successful checkout flow
- [ ] Test subscription_created webhook
- [ ] Test cancellation flow
- [ ] Test resume flow
- [ ] Test payment failure handling
- [ ] Verify premium access is granted/revoked correctly
