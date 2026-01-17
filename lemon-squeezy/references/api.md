# Lemon Squeezy API Reference

> **Reusable Scripts Available:** See [`../scripts/lemon-squeezy-client.js`](../scripts/lemon-squeezy-client.js) for a ready-to-use API client class.

Complete API reference with code examples for all major endpoints.

---

## Table of Contents

- [API Basics](#api-basics)
  - [Base URL](#base-url)
  - [Required Headers](#required-headers)
  - [Rate Limits](#rate-limits)
  - [Response Format](#response-format-jsonapi)
- [Authentication](#authentication)
  - [Getting Your API Key](#getting-your-api-key)
  - [Test vs Live Keys](#test-vs-live-keys)
  - [Environment Setup](#environment-setup)
- [Products & Variants](#products--variants)
  - [List All Products](#list-all-products)
  - [Get Single Product](#get-single-product)
  - [Product Attributes](#product-attributes)
  - [List Product Variants](#list-product-variants)
  - [Variant Attributes](#variant-attributes)
- [Checkouts](#checkouts)
  - [Create Checkout (Dynamic)](#create-checkout-dynamic)
  - [Checkout with Custom Pricing](#checkout-with-custom-pricing)
  - [Checkout with Discount](#checkout-with-discount)
  - [Static Checkout URL Format](#static-checkout-url-format)
- [Orders](#orders)
  - [List Orders](#list-orders)
  - [Get Single Order](#get-single-order)
  - [Order Attributes](#order-attributes)
- [Subscriptions](#subscriptions)
  - [List Subscriptions](#list-subscriptions)
  - [Get Single Subscription](#get-single-subscription)
  - [Subscription Attributes](#subscription-attributes)
  - [Cancel Subscription](#cancel-subscription)
  - [Resume Cancelled Subscription](#resume-cancelled-subscription)
  - [Change Subscription Plan](#change-subscription-plan)
  - [Pause Subscription](#pause-subscription)
  - [Unpause Subscription](#unpause-subscription)
- [License Keys](#license-keys)
  - [List License Keys](#list-license-keys)
  - [Get License Key by Key Value](#get-license-key-by-key-value)
  - [License Key Attributes](#license-key-attributes)
  - [Validate License Key (Public Endpoint)](#validate-license-key-public-endpoint)
  - [Activate License Key](#activate-license-key)
  - [Deactivate License Key](#deactivate-license-key)
- [Customers](#customers)
  - [List Customers](#list-customers)
  - [Get Customer](#get-customer)
  - [Customer Attributes](#customer-attributes)
- [Discounts](#discounts)
  - [List Discounts](#list-discounts)
  - [Create Discount](#create-discount)
- [Subscription Invoices](#subscription-invoices)
  - [List Subscription Invoices](#list-subscription-invoices)
  - [Invoice Attributes](#invoice-attributes)
- [Helper: Lemon Squeezy API Client Class](#helper-lemon-squeezy-api-client-class)

---

## API Basics

### Base URL
```
https://api.lemonsqueezy.com/v1/
```

### Required Headers
```javascript
const headers = {
  'Accept': 'application/vnd.api+json',
  'Content-Type': 'application/vnd.api+json',
  'Authorization': `Bearer ${process.env.LEMON_SQUEEZY_API_KEY}`
};
```

### Rate Limits
- **300 requests per minute**
- Response headers: `X-Ratelimit-Limit`, `X-Ratelimit-Remaining`
- Exceeding returns `429 Too Many Requests`

### Response Format (JSON:API)
```json
{
  "jsonapi": { "version": "1.0" },
  "data": {
    "type": "resource_type",
    "id": "1",
    "attributes": { /* resource data */ },
    "relationships": { /* related resources */ }
  },
  "links": { "self": "..." }
}
```

---

## Authentication

### Getting Your API Key
1. Log into Lemon Squeezy dashboard
2. Go to **Settings → API**
3. Click **Create API Key**
4. Copy immediately (only shown once!)

### Test vs Live Keys
- Test keys: interact with test data only
- Live keys: interact with real data
- Create separate keys for each environment

### Environment Setup
```env
# .env.local (Next.js) or .env
LEMON_SQUEEZY_API_KEY=lsxc_live_xxxxx  # or test key
LEMON_SQUEEZY_WEBHOOK_SECRET=whsec_xxxxx
LEMON_SQUEEZY_STORE_ID=12345
```

---

## Products & Variants

### List All Products
```javascript
async function getProducts() {
  const response = await fetch(
    'https://api.lemonsqueezy.com/v1/products',
    { headers }
  );
  const { data } = await response.json();
  return data;  // Array of products
}
```

### Get Single Product
```javascript
async function getProduct(productId) {
  const response = await fetch(
    `https://api.lemonsqueezy.com/v1/products/${productId}`,
    { headers }
  );
  const { data } = await response.json();
  return data;
}
```

### Product Attributes
```javascript
{
  type: 'products',
  id: '1',
  attributes: {
    store_id: 1,
    name: 'My Product',
    slug: 'my-product',
    description: 'Product description',
    status: 'published',  // 'draft' or 'published'
    status_formatted: 'Published',
    thumb_url: 'https://...',
    large_thumb_url: 'https://...',
    price: 999,  // In cents
    price_formatted: '$9.99',
    from_price: null,  // For variable pricing
    to_price: null,
    pay_what_you_want: false,
    buy_now_url: 'https://store.lemonsqueezy.com/checkout/buy/abc123',
    created_at: '2024-01-01T00:00:00.000000Z',
    updated_at: '2024-01-01T00:00:00.000000Z'
  }
}
```

### List Product Variants
```javascript
async function getVariants(productId) {
  const response = await fetch(
    `https://api.lemonsqueezy.com/v1/variants?filter[product_id]=${productId}`,
    { headers }
  );
  const { data } = await response.json();
  return data;
}
```

### Variant Attributes
```javascript
{
  type: 'variants',
  id: '1',
  attributes: {
    product_id: 1,
    name: 'Monthly',
    slug: 'monthly',
    description: 'Billed monthly',
    price: 999,  // In cents
    is_subscription: true,
    interval: 'month',  // 'day', 'week', 'month', 'year'
    interval_count: 1,
    has_free_trial: false,
    trial_interval: 'day',
    trial_interval_count: 0,
    pay_what_you_want: false,
    min_price: 0,
    suggested_price: 0,
    has_license_keys: false,
    license_activation_limit: 5,
    is_license_limit_unlimited: false,
    license_length_value: 1,
    license_length_unit: 'years',
    sort: 1
  }
}
```

---

## Checkouts

### Create Checkout (Dynamic)
```javascript
async function createCheckout(variantId, userData) {
  const response = await fetch(
    'https://api.lemonsqueezy.com/v1/checkouts',
    {
      method: 'POST',
      headers,
      body: JSON.stringify({
        data: {
          type: 'checkouts',
          attributes: {
            checkout_data: {
              email: userData.email,
              name: userData.name,
              custom: {
                user_id: userData.id  // Your internal user ID
              }
            },
            checkout_options: {
              embed: true,  // For overlay mode
              media: true,
              logo: true,
              desc: true,
              discount: true,
              button_color: '#7c3aed'  // Custom button color
            },
            product_options: {
              redirect_url: 'https://yourapp.com/success',
              receipt_button_text: 'Go to Dashboard',
              receipt_link_url: 'https://yourapp.com/dashboard',
              receipt_thank_you_note: 'Thanks for subscribing!'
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

  const { data } = await response.json();
  return {
    checkoutUrl: data.attributes.url,
    checkoutId: data.id
  };
}
```

### Checkout with Custom Pricing
```javascript
async function createCustomPriceCheckout(variantId, priceInCents) {
  const response = await fetch(
    'https://api.lemonsqueezy.com/v1/checkouts',
    {
      method: 'POST',
      headers,
      body: JSON.stringify({
        data: {
          type: 'checkouts',
          attributes: {
            custom_price: priceInCents  // Override variant price
          },
          relationships: {
            store: { data: { type: 'stores', id: storeId } },
            variant: { data: { type: 'variants', id: variantId } }
          }
        }
      })
    }
  );

  const { data } = await response.json();
  return data.attributes.url;
}
```

### Checkout with Discount
```javascript
async function createCheckoutWithDiscount(variantId, discountCode) {
  // Pre-apply discount code
  const checkoutUrl = `https://yourstore.lemonsqueezy.com/checkout/buy/${variantId}?checkout[discount_code]=${discountCode}`;
  return checkoutUrl;
}
```

### Static Checkout URL Format
```
https://[store-slug].lemonsqueezy.com/checkout/buy/[variant-id]
```

**Query Parameters:**
```
?checkout[email]=user@example.com      # Pre-fill email
&checkout[name]=John Doe               # Pre-fill name
&checkout[discount_code]=SAVE20        # Apply discount
&checkout[custom][user_id]=123         # Custom data (for webhooks)
&embed=1                               # Enable overlay mode
```

---

## Orders

### List Orders
```javascript
async function getOrders(filters = {}) {
  const params = new URLSearchParams();
  if (filters.storeId) params.set('filter[store_id]', filters.storeId);
  if (filters.userEmail) params.set('filter[user_email]', filters.userEmail);

  const response = await fetch(
    `https://api.lemonsqueezy.com/v1/orders?${params}`,
    { headers }
  );
  const { data } = await response.json();
  return data;
}
```

### Get Single Order
```javascript
async function getOrder(orderId) {
  const response = await fetch(
    `https://api.lemonsqueezy.com/v1/orders/${orderId}`,
    { headers }
  );
  const { data } = await response.json();
  return data;
}
```

### Order Attributes
```javascript
{
  type: 'orders',
  id: '1',
  attributes: {
    store_id: 1,
    customer_id: 1,
    identifier: 'abc123-def456',  // UUID
    order_number: 1001,
    user_name: 'John Doe',
    user_email: 'john@example.com',
    currency: 'USD',
    currency_rate: '1.0000',
    subtotal: 999,
    discount_total: 0,
    tax: 0,
    total: 999,
    subtotal_usd: 999,
    discount_total_usd: 0,
    tax_usd: 0,
    total_usd: 999,
    tax_name: null,
    tax_rate: '0.00',
    status: 'paid',  // 'pending', 'failed', 'paid', 'refunded'
    status_formatted: 'Paid',
    refunded: false,
    refunded_at: null,
    first_order_item: {
      id: 1,
      order_id: 1,
      product_id: 1,
      variant_id: 1,
      product_name: 'My Product',
      variant_name: 'Default'
    },
    urls: {
      receipt: 'https://app.lemonsqueezy.com/my-orders/abc123'
    },
    created_at: '2024-01-01T00:00:00.000000Z',
    updated_at: '2024-01-01T00:00:00.000000Z'
  }
}
```

---

## Subscriptions

### List Subscriptions
```javascript
async function getSubscriptions(filters = {}) {
  const params = new URLSearchParams();
  if (filters.storeId) params.set('filter[store_id]', filters.storeId);
  if (filters.userEmail) params.set('filter[user_email]', filters.userEmail);
  if (filters.status) params.set('filter[status]', filters.status);

  const response = await fetch(
    `https://api.lemonsqueezy.com/v1/subscriptions?${params}`,
    { headers }
  );
  const { data } = await response.json();
  return data;
}
```

### Get Single Subscription
```javascript
async function getSubscription(subscriptionId) {
  const response = await fetch(
    `https://api.lemonsqueezy.com/v1/subscriptions/${subscriptionId}`,
    { headers }
  );
  const { data } = await response.json();
  return data;
}
```

### Subscription Attributes
```javascript
{
  type: 'subscriptions',
  id: '1',
  attributes: {
    store_id: 1,
    customer_id: 1,
    order_id: 1,
    order_item_id: 1,
    product_id: 1,
    variant_id: 1,
    product_name: 'My SaaS',
    variant_name: 'Monthly',
    user_name: 'John Doe',
    user_email: 'john@example.com',
    status: 'active',  // See status table
    status_formatted: 'Active',
    card_brand: 'visa',
    card_last_four: '4242',
    pause: null,  // Pause object if paused
    cancelled: false,
    trial_ends_at: null,
    billing_anchor: 1,
    renews_at: '2024-02-01T00:00:00.000000Z',
    ends_at: null,  // Set when cancelled
    created_at: '2024-01-01T00:00:00.000000Z',
    updated_at: '2024-01-01T00:00:00.000000Z',
    test_mode: false,
    urls: {
      update_payment_method: 'https://...',
      customer_portal: 'https://...'
    }
  }
}
```

### Cancel Subscription
```javascript
async function cancelSubscription(subscriptionId) {
  const response = await fetch(
    `https://api.lemonsqueezy.com/v1/subscriptions/${subscriptionId}`,
    {
      method: 'PATCH',
      headers,
      body: JSON.stringify({
        data: {
          type: 'subscriptions',
          id: String(subscriptionId),
          attributes: {
            cancelled: true
          }
        }
      })
    }
  );

  const { data } = await response.json();
  // Subscription will end at data.attributes.ends_at
  return data;
}
```

### Resume Cancelled Subscription
```javascript
async function resumeSubscription(subscriptionId) {
  const response = await fetch(
    `https://api.lemonsqueezy.com/v1/subscriptions/${subscriptionId}`,
    {
      method: 'PATCH',
      headers,
      body: JSON.stringify({
        data: {
          type: 'subscriptions',
          id: String(subscriptionId),
          attributes: {
            cancelled: false
          }
        }
      })
    }
  );

  const { data } = await response.json();
  return data;
}
```

### Change Subscription Plan
```javascript
async function changePlan(subscriptionId, newVariantId, options = {}) {
  const response = await fetch(
    `https://api.lemonsqueezy.com/v1/subscriptions/${subscriptionId}`,
    {
      method: 'PATCH',
      headers,
      body: JSON.stringify({
        data: {
          type: 'subscriptions',
          id: String(subscriptionId),
          attributes: {
            variant_id: newVariantId,
            // Proration options
            invoice_immediately: options.invoiceNow || false,
            disable_prorations: options.noProration || false
          }
        }
      })
    }
  );

  const { data } = await response.json();
  return data;
}
```

### Pause Subscription
```javascript
async function pauseSubscription(subscriptionId, mode = 'void') {
  // mode: 'void' = stop billing, 'free' = keep access but don't charge
  const response = await fetch(
    `https://api.lemonsqueezy.com/v1/subscriptions/${subscriptionId}`,
    {
      method: 'PATCH',
      headers,
      body: JSON.stringify({
        data: {
          type: 'subscriptions',
          id: String(subscriptionId),
          attributes: {
            pause: {
              mode: mode,
              resumes_at: null  // Or specific date
            }
          }
        }
      })
    }
  );

  const { data } = await response.json();
  return data;
}
```

### Unpause Subscription
```javascript
async function unpauseSubscription(subscriptionId) {
  const response = await fetch(
    `https://api.lemonsqueezy.com/v1/subscriptions/${subscriptionId}`,
    {
      method: 'PATCH',
      headers,
      body: JSON.stringify({
        data: {
          type: 'subscriptions',
          id: String(subscriptionId),
          attributes: {
            pause: null
          }
        }
      })
    }
  );

  const { data } = await response.json();
  return data;
}
```

---

## License Keys

### List License Keys
```javascript
async function getLicenseKeys(filters = {}) {
  const params = new URLSearchParams();
  if (filters.orderId) params.set('filter[order_id]', filters.orderId);
  if (filters.productId) params.set('filter[product_id]', filters.productId);

  const response = await fetch(
    `https://api.lemonsqueezy.com/v1/license-keys?${params}`,
    { headers }
  );
  const { data } = await response.json();
  return data;
}
```

### Get License Key by Key Value
```javascript
async function getLicenseByKey(licenseKey) {
  const response = await fetch(
    `https://api.lemonsqueezy.com/v1/license-keys?filter[key]=${licenseKey}`,
    { headers }
  );
  const { data } = await response.json();
  return data[0] || null;
}
```

### License Key Attributes
```javascript
{
  type: 'license-keys',
  id: '1',
  attributes: {
    store_id: 1,
    customer_id: 1,
    order_id: 1,
    order_item_id: 1,
    product_id: 1,
    user_name: 'John Doe',
    user_email: 'john@example.com',
    key: 'XXXXX-XXXXX-XXXXX-XXXXX',
    key_short: 'XXXXX...XXXXX',
    activation_limit: 5,
    instances_count: 2,  // Current activations
    disabled: false,
    status: 'active',  // 'active', 'inactive', 'expired', 'disabled'
    status_formatted: 'Active',
    expires_at: null,  // Or expiration date
    created_at: '2024-01-01T00:00:00.000000Z'
  }
}
```

### Validate License Key (Public Endpoint)
```javascript
// This endpoint doesn't require API key authentication
async function validateLicense(licenseKey, instanceId = null) {
  const response = await fetch(
    'https://api.lemonsqueezy.com/v1/licenses/validate',
    {
      method: 'POST',
      headers: {
        'Accept': 'application/json',
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        license_key: licenseKey,
        instance_id: instanceId  // Optional: validate specific instance
      })
    }
  );

  const data = await response.json();
  return {
    valid: data.valid,
    error: data.error,
    license_key: data.license_key,
    instance: data.instance,
    meta: data.meta
  };
}
```

### Activate License Key
```javascript
async function activateLicense(licenseKey, instanceName) {
  const response = await fetch(
    'https://api.lemonsqueezy.com/v1/licenses/activate',
    {
      method: 'POST',
      headers: {
        'Accept': 'application/json',
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        license_key: licenseKey,
        instance_name: instanceName  // e.g., "Johns MacBook Pro"
      })
    }
  );

  const data = await response.json();
  return {
    activated: data.activated,
    error: data.error,
    instance: data.instance,  // Contains instance_id
    license_key: data.license_key
  };
}
```

### Deactivate License Key
```javascript
async function deactivateLicense(licenseKey, instanceId) {
  const response = await fetch(
    'https://api.lemonsqueezy.com/v1/licenses/deactivate',
    {
      method: 'POST',
      headers: {
        'Accept': 'application/json',
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        license_key: licenseKey,
        instance_id: instanceId
      })
    }
  );

  const data = await response.json();
  return {
    deactivated: data.deactivated,
    error: data.error
  };
}
```

---

## Customers

### List Customers
```javascript
async function getCustomers(email = null) {
  const url = email
    ? `https://api.lemonsqueezy.com/v1/customers?filter[email]=${email}`
    : 'https://api.lemonsqueezy.com/v1/customers';

  const response = await fetch(url, { headers });
  const { data } = await response.json();
  return data;
}
```

### Get Customer
```javascript
async function getCustomer(customerId) {
  const response = await fetch(
    `https://api.lemonsqueezy.com/v1/customers/${customerId}`,
    { headers }
  );
  const { data } = await response.json();
  return data;
}
```

### Customer Attributes
```javascript
{
  type: 'customers',
  id: '1',
  attributes: {
    store_id: 1,
    name: 'John Doe',
    email: 'john@example.com',
    status: 'subscribed',  // 'subscribed', 'unsubscribed', 'archived'
    city: null,
    region: null,
    country: 'US',
    total_revenue_currency: 2997,
    mrr: 999,
    status_formatted: 'Subscribed',
    country_formatted: 'United States',
    total_revenue_currency_formatted: '$29.97',
    mrr_formatted: '$9.99',
    urls: {
      customer_portal: 'https://...'
    },
    created_at: '2024-01-01T00:00:00.000000Z'
  }
}
```

---

## Discounts

### List Discounts
```javascript
async function getDiscounts() {
  const response = await fetch(
    'https://api.lemonsqueezy.com/v1/discounts',
    { headers }
  );
  const { data } = await response.json();
  return data;
}
```

### Create Discount
```javascript
async function createDiscount(options) {
  const response = await fetch(
    'https://api.lemonsqueezy.com/v1/discounts',
    {
      method: 'POST',
      headers,
      body: JSON.stringify({
        data: {
          type: 'discounts',
          attributes: {
            name: options.name,
            code: options.code,
            amount: options.amount,  // In cents if fixed, percentage if percent
            amount_type: options.type,  // 'fixed' or 'percent'
            is_limited_to_products: options.productIds?.length > 0,
            is_limited_redemptions: options.maxRedemptions > 0,
            max_redemptions: options.maxRedemptions || 0,
            starts_at: options.startsAt,
            expires_at: options.expiresAt
          },
          relationships: {
            store: {
              data: { type: 'stores', id: process.env.LEMON_SQUEEZY_STORE_ID }
            }
          }
        }
      })
    }
  );

  const { data } = await response.json();
  return data;
}
```

---

## Subscription Invoices

### List Subscription Invoices
```javascript
async function getInvoices(subscriptionId) {
  const response = await fetch(
    `https://api.lemonsqueezy.com/v1/subscription-invoices?filter[subscription_id]=${subscriptionId}`,
    { headers }
  );
  const { data } = await response.json();
  return data;
}
```

### Invoice Attributes
```javascript
{
  type: 'subscription-invoices',
  id: '1',
  attributes: {
    store_id: 1,
    subscription_id: 1,
    billing_reason: 'renewal',  // 'initial', 'renewal', 'updated'
    card_brand: 'visa',
    card_last_four: '4242',
    currency: 'USD',
    currency_rate: '1.0000',
    subtotal: 999,
    discount_total: 0,
    tax: 0,
    total: 999,
    status: 'paid',  // 'pending', 'paid', 'void', 'refunded'
    refunded: false,
    refunded_at: null,
    urls: {
      invoice_url: 'https://...'
    },
    created_at: '2024-01-01T00:00:00.000000Z'
  }
}
```

---

## Helper: Lemon Squeezy API Client Class

For a complete, ready-to-use API client class, see [`../scripts/lemon-squeezy-client.js`](../scripts/lemon-squeezy-client.js).

Quick usage:
```javascript
const { LemonSqueezyClient } = require('./scripts/lemon-squeezy-client');

const client = new LemonSqueezyClient(process.env.LEMON_SQUEEZY_API_KEY, {
  storeId: process.env.LEMON_SQUEEZY_STORE_ID
});

// Create checkout
const checkout = await client.createCheckout('123456', null, {
  email: 'user@example.com',
  customData: { user_id: 'abc123' }
});

// Get subscription
const subscription = await client.getSubscription('sub_123');

// Cancel subscription
await client.cancelSubscription('sub_123');
```
