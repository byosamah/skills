# Lemon Squeezy + React/Vite Implementation Guide

> **Reusable Scripts Available:**
> - [`../scripts/verify-webhook.js`](../scripts/verify-webhook.js) - Webhook signature verification
> - [`../scripts/lemon-squeezy-client.js`](../scripts/lemon-squeezy-client.js) - API client class

Guide for implementing Lemon Squeezy in a React application with a separate backend.

---

## Table of Contents

- [Architecture Overview](#architecture-overview)
- [Frontend Setup](#frontend-setup)
  - [1. Environment Variables](#1-environment-variables)
  - [2. Add Lemon.js for Checkout Overlay](#2-add-lemonjs-for-checkout-overlay)
- [React Hooks](#react-hooks)
  - [useCheckout Hook](#usecheckout-hook)
  - [useSubscription Hook](#usesubscription-hook)
  - [usePurchases Hook (for one-time purchases)](#usepurchases-hook-for-one-time-purchases)
- [UI Components](#ui-components)
  - [Checkout Button](#checkout-button)
  - [Pricing Cards](#pricing-cards)
  - [Subscription Status Card](#subscription-status-card)
  - [Customer Portal Link](#customer-portal-link)
- [Static Checkout URLs (Simplest Approach)](#static-checkout-urls-simplest-approach)
- [Context Provider (Optional)](#context-provider-optional)
- [Protecting Routes](#protecting-routes)
  - [With React Router](#with-react-router)
- [Backend Requirements](#backend-requirements)
- [TypeScript Types](#typescript-types)
- [Testing Tips](#testing-tips)

Guide for implementing Lemon Squeezy in a React application with a separate backend.

## Architecture Overview

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│   React App     │────▶│   Your Backend  │────▶│  Lemon Squeezy  │
│   (Frontend)    │◀────│   (Node/etc)    │◀────│      API        │
└─────────────────┘     └─────────────────┘     └─────────────────┘
                               │
                               ▼
                        ┌─────────────────┐
                        │    Webhooks     │
                        └─────────────────┘
```

**Key Points:**
- React handles UI and user interactions
- Backend creates checkouts and handles webhooks
- Never expose API keys in frontend code

---

## Frontend Setup

### 1. Environment Variables

```env
# .env (Vite)
VITE_API_URL=http://localhost:3001
VITE_LEMON_SQUEEZY_STORE_SLUG=your-store
```

### 2. Add Lemon.js for Checkout Overlay

```html
<!-- index.html -->
<!DOCTYPE html>
<html>
  <head>
    <script src="https://assets.lemonsqueezy.com/lemon.js" defer></script>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>
```

---

## React Hooks

### useCheckout Hook

```tsx
// hooks/useCheckout.ts
import { useState } from 'react';

interface CheckoutOptions {
  variantId: string;
  email?: string;
  name?: string;
  customData?: Record<string, string>;
}

interface UseCheckoutReturn {
  createCheckout: (options: CheckoutOptions) => Promise<void>;
  loading: boolean;
  error: string | null;
}

export function useCheckout(): UseCheckoutReturn {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const createCheckout = async (options: CheckoutOptions) => {
    setLoading(true);
    setError(null);

    try {
      const response = await fetch(`${import.meta.env.VITE_API_URL}/api/checkout`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${localStorage.getItem('token')}`  // Your auth token
        },
        body: JSON.stringify(options)
      });

      if (!response.ok) {
        throw new Error('Failed to create checkout');
      }

      const data = await response.json();

      // Open checkout (choose one):

      // Option 1: Redirect to checkout page
      // window.location.href = data.checkoutUrl;

      // Option 2: Open as overlay (better UX)
      if ((window as any).LemonSqueezy) {
        (window as any).LemonSqueezy.Url.Open(data.checkoutUrl);
      } else {
        // Fallback to redirect if Lemon.js not loaded
        window.location.href = data.checkoutUrl;
      }

    } catch (err) {
      setError(err instanceof Error ? err.message : 'Checkout failed');
      throw err;
    } finally {
      setLoading(false);
    }
  };

  return { createCheckout, loading, error };
}
```

### useSubscription Hook

```tsx
// hooks/useSubscription.ts
import { useState, useEffect, useCallback } from 'react';

interface Subscription {
  id: string;
  status: 'active' | 'cancelled' | 'expired' | 'past_due' | 'paused';
  productName: string;
  variantName: string;
  renewsAt: string | null;
  endsAt: string | null;
  cardBrand: string;
  cardLastFour: string;
  updatePaymentUrl: string;
  customerPortalUrl: string;
}

interface UseSubscriptionReturn {
  subscription: Subscription | null;
  loading: boolean;
  error: string | null;
  refresh: () => Promise<void>;
  cancel: () => Promise<void>;
  resume: () => Promise<void>;
}

export function useSubscription(): UseSubscriptionReturn {
  const [subscription, setSubscription] = useState<Subscription | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetchSubscription = useCallback(async () => {
    setLoading(true);
    setError(null);

    try {
      const response = await fetch(`${import.meta.env.VITE_API_URL}/api/subscription`, {
        headers: {
          'Authorization': `Bearer ${localStorage.getItem('token')}`
        }
      });

      if (!response.ok) {
        if (response.status === 404) {
          setSubscription(null);
          return;
        }
        throw new Error('Failed to fetch subscription');
      }

      const data = await response.json();
      setSubscription(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to load subscription');
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchSubscription();
  }, [fetchSubscription]);

  const cancel = async () => {
    if (!subscription) return;

    try {
      await fetch(`${import.meta.env.VITE_API_URL}/api/subscription/${subscription.id}`, {
        method: 'PATCH',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${localStorage.getItem('token')}`
        },
        body: JSON.stringify({ action: 'cancel' })
      });

      await fetchSubscription();
    } catch (err) {
      setError('Failed to cancel subscription');
    }
  };

  const resume = async () => {
    if (!subscription) return;

    try {
      await fetch(`${import.meta.env.VITE_API_URL}/api/subscription/${subscription.id}`, {
        method: 'PATCH',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${localStorage.getItem('token')}`
        },
        body: JSON.stringify({ action: 'resume' })
      });

      await fetchSubscription();
    } catch (err) {
      setError('Failed to resume subscription');
    }
  };

  return {
    subscription,
    loading,
    error,
    refresh: fetchSubscription,
    cancel,
    resume
  };
}
```

### usePurchases Hook (for one-time purchases)

```tsx
// hooks/usePurchases.ts
import { useState, useEffect } from 'react';

interface Purchase {
  id: string;
  productId: string;
  productName: string;
  total: number;
  currency: string;
  purchasedAt: string;
}

export function usePurchases() {
  const [purchases, setPurchases] = useState<Purchase[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchPurchases = async () => {
      try {
        const response = await fetch(`${import.meta.env.VITE_API_URL}/api/purchases`, {
          headers: {
            'Authorization': `Bearer ${localStorage.getItem('token')}`
          }
        });
        const data = await response.json();
        setPurchases(data);
      } catch (err) {
        console.error('Failed to fetch purchases:', err);
      } finally {
        setLoading(false);
      }
    };

    fetchPurchases();
  }, []);

  const hasPurchased = (productId: string) => {
    return purchases.some(p => p.productId === productId);
  };

  return { purchases, loading, hasPurchased };
}
```

---

## UI Components

### Checkout Button

```tsx
// components/CheckoutButton.tsx
import { useCheckout } from '../hooks/useCheckout';

interface CheckoutButtonProps {
  variantId: string;
  children: React.ReactNode;
  className?: string;
}

export function CheckoutButton({ variantId, children, className }: CheckoutButtonProps) {
  const { createCheckout, loading, error } = useCheckout();

  const handleClick = async () => {
    try {
      await createCheckout({ variantId });
    } catch (err) {
      // Error is handled in hook
    }
  };

  return (
    <div>
      <button
        onClick={handleClick}
        disabled={loading}
        className={className}
      >
        {loading ? 'Loading...' : children}
      </button>
      {error && <p className="text-red-500 text-sm mt-1">{error}</p>}
    </div>
  );
}
```

### Pricing Cards

```tsx
// components/PricingCards.tsx
import { CheckoutButton } from './CheckoutButton';

interface Plan {
  name: string;
  price: string;
  period: string;
  description: string;
  features: string[];
  variantId: string;
  popular?: boolean;
}

const plans: Plan[] = [
  {
    name: 'Monthly',
    price: '$9',
    period: '/month',
    description: 'Perfect for getting started',
    features: [
      'All core features',
      'Email support',
      'Cancel anytime'
    ],
    variantId: '123456'  // Replace with your variant ID
  },
  {
    name: 'Yearly',
    price: '$90',
    period: '/year',
    description: 'Save 25% with annual billing',
    features: [
      'All core features',
      'Priority support',
      '2 months free',
      'Cancel anytime'
    ],
    variantId: '123457',  // Replace with your variant ID
    popular: true
  }
];

export function PricingCards() {
  return (
    <div className="grid md:grid-cols-2 gap-6 max-w-4xl mx-auto">
      {plans.map((plan) => (
        <div
          key={plan.name}
          className={`
            relative rounded-2xl border p-8
            ${plan.popular ? 'border-blue-500 shadow-lg' : 'border-gray-200'}
          `}
        >
          {plan.popular && (
            <span className="absolute -top-3 left-1/2 -translate-x-1/2 bg-blue-500 text-white px-4 py-1 rounded-full text-sm">
              Most Popular
            </span>
          )}

          <h3 className="text-xl font-bold">{plan.name}</h3>
          <p className="text-gray-500 mt-1">{plan.description}</p>

          <div className="mt-4">
            <span className="text-4xl font-bold">{plan.price}</span>
            <span className="text-gray-500">{plan.period}</span>
          </div>

          <ul className="mt-6 space-y-3">
            {plan.features.map((feature, i) => (
              <li key={i} className="flex items-center gap-2">
                <span className="text-green-500">✓</span>
                {feature}
              </li>
            ))}
          </ul>

          <CheckoutButton
            variantId={plan.variantId}
            className={`
              w-full mt-8 py-3 px-6 rounded-lg font-medium
              ${plan.popular
                ? 'bg-blue-500 text-white hover:bg-blue-600'
                : 'bg-gray-100 hover:bg-gray-200'
              }
            `}
          >
            Get Started
          </CheckoutButton>
        </div>
      ))}
    </div>
  );
}
```

### Subscription Status Card

```tsx
// components/SubscriptionStatus.tsx
import { useSubscription } from '../hooks/useSubscription';

export function SubscriptionStatus() {
  const { subscription, loading, error, cancel, resume } = useSubscription();

  if (loading) {
    return <div className="animate-pulse h-48 bg-gray-100 rounded-lg" />;
  }

  if (error) {
    return <div className="text-red-500">{error}</div>;
  }

  if (!subscription) {
    return (
      <div className="p-6 border rounded-lg">
        <p className="text-gray-500">No active subscription</p>
        <a href="/pricing" className="text-blue-500 hover:underline mt-2 inline-block">
          View plans →
        </a>
      </div>
    );
  }

  const statusColors: Record<string, string> = {
    active: 'bg-green-100 text-green-800',
    cancelled: 'bg-yellow-100 text-yellow-800',
    expired: 'bg-red-100 text-red-800',
    past_due: 'bg-orange-100 text-orange-800',
    paused: 'bg-gray-100 text-gray-800'
  };

  return (
    <div className="border rounded-lg p-6">
      <div className="flex justify-between items-start">
        <div>
          <h3 className="text-lg font-semibold">{subscription.productName}</h3>
          <p className="text-gray-500">{subscription.variantName}</p>
        </div>
        <span className={`px-3 py-1 rounded-full text-sm ${statusColors[subscription.status]}`}>
          {subscription.status}
        </span>
      </div>

      <div className="mt-6 grid grid-cols-2 gap-4">
        {subscription.renewsAt && (
          <div>
            <p className="text-sm text-gray-500">Next billing date</p>
            <p className="font-medium">
              {new Date(subscription.renewsAt).toLocaleDateString()}
            </p>
          </div>
        )}

        {subscription.endsAt && (
          <div>
            <p className="text-sm text-gray-500">Access until</p>
            <p className="font-medium text-yellow-600">
              {new Date(subscription.endsAt).toLocaleDateString()}
            </p>
          </div>
        )}

        <div>
          <p className="text-sm text-gray-500">Payment method</p>
          <p className="font-medium capitalize">
            {subscription.cardBrand} •••• {subscription.cardLastFour}
          </p>
        </div>
      </div>

      <div className="mt-6 flex flex-wrap gap-3">
        {subscription.status === 'active' && (
          <button
            onClick={cancel}
            className="px-4 py-2 border border-red-500 text-red-500 rounded-lg hover:bg-red-50"
          >
            Cancel Subscription
          </button>
        )}

        {subscription.status === 'cancelled' && (
          <button
            onClick={resume}
            className="px-4 py-2 bg-blue-500 text-white rounded-lg hover:bg-blue-600"
          >
            Resume Subscription
          </button>
        )}

        <a
          href={subscription.updatePaymentUrl}
          target="_blank"
          rel="noopener noreferrer"
          className="px-4 py-2 border rounded-lg hover:bg-gray-50"
        >
          Update Payment Method
        </a>

        <a
          href={subscription.customerPortalUrl}
          target="_blank"
          rel="noopener noreferrer"
          className="px-4 py-2 border rounded-lg hover:bg-gray-50"
        >
          Customer Portal
        </a>
      </div>
    </div>
  );
}
```

### Customer Portal Link

```tsx
// components/CustomerPortalLink.tsx
import { useSubscription } from '../hooks/useSubscription';

export function CustomerPortalLink() {
  const { subscription } = useSubscription();

  if (!subscription) return null;

  return (
    <a
      href={subscription.customerPortalUrl}
      target="_blank"
      rel="noopener noreferrer"
      className="flex items-center gap-2 text-blue-500 hover:underline"
    >
      <span>Manage Billing</span>
      <span>→</span>
    </a>
  );
}
```

---

## Static Checkout URLs (Simplest Approach)

If you don't need dynamic checkouts, use static URLs directly:

```tsx
// Simple direct link
function BuyButton() {
  const checkoutUrl = 'https://your-store.lemonsqueezy.com/checkout/buy/123456';

  return (
    <a
      href={checkoutUrl}
      target="_blank"
      rel="noopener noreferrer"
      className="btn-primary"
    >
      Buy Now
    </a>
  );
}

// With pre-filled data
function BuyButtonWithEmail({ userEmail }: { userEmail: string }) {
  const baseUrl = 'https://your-store.lemonsqueezy.com/checkout/buy/123456';
  const checkoutUrl = `${baseUrl}?checkout[email]=${encodeURIComponent(userEmail)}`;

  return (
    <a href={checkoutUrl} target="_blank" rel="noopener noreferrer">
      Buy Now
    </a>
  );
}

// With custom data for webhook matching
function BuyButtonWithUserId({ userId, userEmail }: { userId: string; userEmail: string }) {
  const baseUrl = 'https://your-store.lemonsqueezy.com/checkout/buy/123456';
  const params = new URLSearchParams({
    'checkout[email]': userEmail,
    'checkout[custom][user_id]': userId
  });

  return (
    <a href={`${baseUrl}?${params}`} target="_blank" rel="noopener noreferrer">
      Buy Now
    </a>
  );
}
```

---

## Context Provider (Optional)

For app-wide subscription state:

```tsx
// context/SubscriptionContext.tsx
import { createContext, useContext, ReactNode } from 'react';
import { useSubscription } from '../hooks/useSubscription';

interface Subscription {
  id: string;
  status: string;
  // ... other fields
}

interface SubscriptionContextType {
  subscription: Subscription | null;
  loading: boolean;
  isPremium: boolean;
  refresh: () => Promise<void>;
}

const SubscriptionContext = createContext<SubscriptionContextType | null>(null);

export function SubscriptionProvider({ children }: { children: ReactNode }) {
  const { subscription, loading, refresh } = useSubscription();

  const isPremium = subscription?.status === 'active' ||
                    subscription?.status === 'cancelled';  // Still has access

  return (
    <SubscriptionContext.Provider value={{ subscription, loading, isPremium, refresh }}>
      {children}
    </SubscriptionContext.Provider>
  );
}

export function useSubscriptionContext() {
  const context = useContext(SubscriptionContext);
  if (!context) {
    throw new Error('useSubscriptionContext must be used within SubscriptionProvider');
  }
  return context;
}

// Usage in components
function PremiumFeature() {
  const { isPremium, loading } = useSubscriptionContext();

  if (loading) return <div>Loading...</div>;

  if (!isPremium) {
    return (
      <div>
        <p>This feature requires a premium subscription</p>
        <a href="/pricing">Upgrade now</a>
      </div>
    );
  }

  return <div>Premium content here!</div>;
}
```

---

## Protecting Routes

### With React Router

```tsx
// components/ProtectedRoute.tsx
import { Navigate, Outlet } from 'react-router-dom';
import { useSubscriptionContext } from '../context/SubscriptionContext';

export function PremiumRoute() {
  const { isPremium, loading } = useSubscriptionContext();

  if (loading) {
    return <div>Loading...</div>;
  }

  if (!isPremium) {
    return <Navigate to="/pricing" replace />;
  }

  return <Outlet />;
}

// In your router
import { BrowserRouter, Routes, Route } from 'react-router-dom';

function App() {
  return (
    <SubscriptionProvider>
      <BrowserRouter>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/pricing" element={<Pricing />} />

          {/* Premium routes */}
          <Route element={<PremiumRoute />}>
            <Route path="/dashboard" element={<Dashboard />} />
            <Route path="/premium-feature" element={<PremiumFeature />} />
          </Route>
        </Routes>
      </BrowserRouter>
    </SubscriptionProvider>
  );
}
```

---

## Backend Requirements

Your backend needs these endpoints:

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/api/checkout` | POST | Create Lemon Squeezy checkout |
| `/api/subscription` | GET | Get user's subscription |
| `/api/subscription/:id` | PATCH | Cancel/resume subscription |
| `/api/purchases` | GET | List user's purchases |
| `/api/webhooks/lemon-squeezy` | POST | Handle webhooks |

See `NODEJS-GUIDE.md` for backend implementation.

---

## TypeScript Types

```typescript
// types/lemon-squeezy.ts

export interface LemonSqueezyCheckout {
  id: string;
  url: string;
}

export interface LemonSqueezySubscription {
  id: string;
  status: SubscriptionStatus;
  product_id: number;
  variant_id: number;
  product_name: string;
  variant_name: string;
  user_email: string;
  renews_at: string | null;
  ends_at: string | null;
  trial_ends_at: string | null;
  card_brand: string;
  card_last_four: string;
  urls: {
    update_payment_method: string;
    customer_portal: string;
  };
}

export type SubscriptionStatus =
  | 'active'
  | 'cancelled'
  | 'expired'
  | 'past_due'
  | 'paused'
  | 'on_trial';

export interface LemonSqueezyOrder {
  id: string;
  status: 'pending' | 'paid' | 'failed' | 'refunded';
  total: number;
  currency: string;
  user_email: string;
  first_order_item: {
    product_id: number;
    variant_id: number;
    product_name: string;
    variant_name: string;
  };
}

// Extend Window for Lemon.js
declare global {
  interface Window {
    LemonSqueezy: {
      Url: {
        Open: (url: string) => void;
        Close: () => void;
      };
    };
  }
}
```

---

## Testing Tips

1. **Use test mode** - Create test API keys and products
2. **Test card numbers**:
   - `4242 4242 4242 4242` - Success
   - `4000 0000 0000 0002` - Declined
3. **Check webhook delivery** in Lemon Squeezy dashboard
4. **Use browser devtools** to debug checkout flow
