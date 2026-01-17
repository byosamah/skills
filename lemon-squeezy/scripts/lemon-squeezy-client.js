/**
 * Lemon Squeezy API Client
 *
 * A reusable client class for interacting with the Lemon Squeezy API.
 * Copy this into your project or use as reference.
 *
 * Usage:
 *   const { LemonSqueezyClient } = require('./lemon-squeezy-client');
 *   const client = new LemonSqueezyClient(process.env.LEMON_SQUEEZY_API_KEY);
 *
 *   // Create a checkout
 *   const checkout = await client.createCheckout(variantId, storeId, { email: 'user@example.com' });
 *
 *   // Get a subscription
 *   const subscription = await client.getSubscription(subscriptionId);
 *
 * Environment Variables Required:
 *   LEMON_SQUEEZY_API_KEY - Your API key from Settings → API
 *   LEMON_SQUEEZY_STORE_ID - Your store ID (optional, can pass to methods)
 */

const BASE_URL = 'https://api.lemonsqueezy.com/v1';

/**
 * Lemon Squeezy API Client
 */
class LemonSqueezyClient {
  /**
   * Create a new Lemon Squeezy client
   * @param {string} apiKey - Your Lemon Squeezy API key
   * @param {Object} options - Optional configuration
   * @param {string} options.storeId - Default store ID to use
   */
  constructor(apiKey, options = {}) {
    if (!apiKey) {
      throw new Error('LemonSqueezyClient: apiKey is required');
    }

    this.apiKey = apiKey;
    this.storeId = options.storeId || null;
    this.headers = {
      Accept: 'application/vnd.api+json',
      'Content-Type': 'application/vnd.api+json',
      Authorization: `Bearer ${apiKey}`,
    };
  }

  /**
   * Make an API request
   * @private
   */
  async request(endpoint, options = {}) {
    const url = `${BASE_URL}${endpoint}`;

    const response = await fetch(url, {
      ...options,
      headers: {
        ...this.headers,
        ...options.headers,
      },
    });

    const data = await response.json();

    if (!response.ok) {
      const errorMessage =
        data.errors?.[0]?.detail || data.message || 'API request failed';
      const error = new Error(errorMessage);
      error.status = response.status;
      error.data = data;
      throw error;
    }

    return data;
  }

  // ============================================================
  // PRODUCTS
  // ============================================================

  /**
   * List all products
   * @param {Object} filters - Optional filters
   * @param {string} filters.storeId - Filter by store ID
   * @returns {Promise<Array>} Array of products
   */
  async getProducts(filters = {}) {
    const params = new URLSearchParams();
    if (filters.storeId || this.storeId) {
      params.set('filter[store_id]', filters.storeId || this.storeId);
    }

    const query = params.toString();
    const { data } = await this.request(`/products${query ? `?${query}` : ''}`);
    return data;
  }

  /**
   * Get a single product
   * @param {string} productId - Product ID
   * @returns {Promise<Object>} Product object
   */
  async getProduct(productId) {
    const { data } = await this.request(`/products/${productId}`);
    return data;
  }

  // ============================================================
  // VARIANTS
  // ============================================================

  /**
   * List variants for a product
   * @param {string} productId - Product ID
   * @returns {Promise<Array>} Array of variants
   */
  async getVariants(productId) {
    const { data } = await this.request(
      `/variants?filter[product_id]=${productId}`
    );
    return data;
  }

  /**
   * Get a single variant
   * @param {string} variantId - Variant ID
   * @returns {Promise<Object>} Variant object
   */
  async getVariant(variantId) {
    const { data } = await this.request(`/variants/${variantId}`);
    return data;
  }

  // ============================================================
  // CHECKOUTS
  // ============================================================

  /**
   * Create a checkout
   * @param {string} variantId - The variant ID to purchase
   * @param {string} storeId - Store ID (uses default if not provided)
   * @param {Object} options - Checkout options
   * @param {string} options.email - Pre-fill customer email
   * @param {string} options.name - Pre-fill customer name
   * @param {Object} options.customData - Custom data for webhooks (e.g., { user_id: '123' })
   * @param {string} options.redirectUrl - URL to redirect after purchase
   * @param {boolean} options.embed - Enable embed mode
   * @returns {Promise<Object>} Checkout object with URL
   *
   * @example
   * const checkout = await client.createCheckout('123456', 'store123', {
   *   email: 'user@example.com',
   *   customData: { user_id: 'abc123' },
   *   redirectUrl: 'https://myapp.com/success'
   * });
   * // Redirect user to checkout.url
   */
  async createCheckout(variantId, storeId, options = {}) {
    const actualStoreId = storeId || this.storeId;
    if (!actualStoreId) {
      throw new Error('createCheckout: storeId is required');
    }

    const body = {
      data: {
        type: 'checkouts',
        attributes: {
          checkout_data: {
            email: options.email,
            name: options.name,
            custom: options.customData,
          },
          checkout_options: {
            embed: options.embed ?? true,
            media: true,
            logo: true,
          },
          product_options: {
            redirect_url: options.redirectUrl,
            receipt_button_text: options.receiptButtonText || 'Go to Dashboard',
            receipt_link_url: options.redirectUrl,
          },
        },
        relationships: {
          store: {
            data: { type: 'stores', id: String(actualStoreId) },
          },
          variant: {
            data: { type: 'variants', id: String(variantId) },
          },
        },
      },
    };

    const { data } = await this.request('/checkouts', {
      method: 'POST',
      body: JSON.stringify(body),
    });

    return {
      id: data.id,
      url: data.attributes.url,
      expiresAt: data.attributes.expires_at,
    };
  }

  // ============================================================
  // SUBSCRIPTIONS
  // ============================================================

  /**
   * List subscriptions
   * @param {Object} filters - Optional filters
   * @param {string} filters.storeId - Filter by store ID
   * @param {string} filters.userEmail - Filter by user email
   * @param {string} filters.status - Filter by status
   * @returns {Promise<Array>} Array of subscriptions
   */
  async getSubscriptions(filters = {}) {
    const params = new URLSearchParams();
    if (filters.storeId) params.set('filter[store_id]', filters.storeId);
    if (filters.userEmail) params.set('filter[user_email]', filters.userEmail);
    if (filters.status) params.set('filter[status]', filters.status);

    const query = params.toString();
    const { data } = await this.request(
      `/subscriptions${query ? `?${query}` : ''}`
    );
    return data.map(this._formatSubscription);
  }

  /**
   * Get a single subscription
   * @param {string} subscriptionId - Subscription ID
   * @returns {Promise<Object>} Subscription object
   */
  async getSubscription(subscriptionId) {
    const { data } = await this.request(`/subscriptions/${subscriptionId}`);
    return this._formatSubscription(data);
  }

  /**
   * Cancel a subscription
   * @param {string} subscriptionId - Subscription ID
   * @returns {Promise<Object>} Updated subscription object
   */
  async cancelSubscription(subscriptionId) {
    const { data } = await this.request(`/subscriptions/${subscriptionId}`, {
      method: 'PATCH',
      body: JSON.stringify({
        data: {
          type: 'subscriptions',
          id: String(subscriptionId),
          attributes: { cancelled: true },
        },
      }),
    });
    return this._formatSubscription(data);
  }

  /**
   * Resume a cancelled subscription
   * @param {string} subscriptionId - Subscription ID
   * @returns {Promise<Object>} Updated subscription object
   */
  async resumeSubscription(subscriptionId) {
    const { data } = await this.request(`/subscriptions/${subscriptionId}`, {
      method: 'PATCH',
      body: JSON.stringify({
        data: {
          type: 'subscriptions',
          id: String(subscriptionId),
          attributes: { cancelled: false },
        },
      }),
    });
    return this._formatSubscription(data);
  }

  /**
   * Change subscription plan
   * @param {string} subscriptionId - Subscription ID
   * @param {string} newVariantId - New variant ID
   * @param {Object} options - Optional options
   * @param {boolean} options.invoiceImmediately - Charge immediately if upgrading
   * @param {boolean} options.disableProrations - Disable proration adjustments
   * @returns {Promise<Object>} Updated subscription object
   */
  async changeSubscriptionPlan(subscriptionId, newVariantId, options = {}) {
    const { data } = await this.request(`/subscriptions/${subscriptionId}`, {
      method: 'PATCH',
      body: JSON.stringify({
        data: {
          type: 'subscriptions',
          id: String(subscriptionId),
          attributes: {
            variant_id: newVariantId,
            invoice_immediately: options.invoiceImmediately || false,
            disable_prorations: options.disableProrations || false,
          },
        },
      }),
    });
    return this._formatSubscription(data);
  }

  /**
   * Pause a subscription
   * @param {string} subscriptionId - Subscription ID
   * @param {string} mode - Pause mode: 'void' (stop billing) or 'free' (keep access)
   * @param {string} resumesAt - Optional date to automatically resume
   * @returns {Promise<Object>} Updated subscription object
   */
  async pauseSubscription(subscriptionId, mode = 'void', resumesAt = null) {
    const { data } = await this.request(`/subscriptions/${subscriptionId}`, {
      method: 'PATCH',
      body: JSON.stringify({
        data: {
          type: 'subscriptions',
          id: String(subscriptionId),
          attributes: {
            pause: { mode, resumes_at: resumesAt },
          },
        },
      }),
    });
    return this._formatSubscription(data);
  }

  /**
   * Unpause a subscription
   * @param {string} subscriptionId - Subscription ID
   * @returns {Promise<Object>} Updated subscription object
   */
  async unpauseSubscription(subscriptionId) {
    const { data } = await this.request(`/subscriptions/${subscriptionId}`, {
      method: 'PATCH',
      body: JSON.stringify({
        data: {
          type: 'subscriptions',
          id: String(subscriptionId),
          attributes: { pause: null },
        },
      }),
    });
    return this._formatSubscription(data);
  }

  /**
   * Format subscription response
   * @private
   */
  _formatSubscription(data) {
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
      customerPortalUrl: attrs.urls?.customer_portal,
    };
  }

  // ============================================================
  // LICENSE KEYS
  // ============================================================

  /**
   * Validate a license key (public endpoint - no API key required)
   * @param {string} licenseKey - The license key to validate
   * @param {string} instanceId - Optional instance ID to validate
   * @returns {Promise<Object>} Validation result
   *
   * @example
   * const result = await client.validateLicenseKey('XXXXX-XXXXX-XXXXX-XXXXX');
   * if (result.valid) {
   *   console.log('License is valid!');
   * }
   */
  async validateLicenseKey(licenseKey, instanceId = null) {
    // This endpoint doesn't require API key authentication
    const response = await fetch(`${BASE_URL}/licenses/validate`, {
      method: 'POST',
      headers: {
        Accept: 'application/json',
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        license_key: licenseKey,
        instance_id: instanceId,
      }),
    });

    const data = await response.json();
    return {
      valid: data.valid,
      error: data.error,
      licenseKey: data.license_key,
      instance: data.instance,
      meta: data.meta,
    };
  }

  /**
   * Activate a license key
   * @param {string} licenseKey - The license key to activate
   * @param {string} instanceName - Name for this activation (e.g., "John's MacBook")
   * @returns {Promise<Object>} Activation result with instance ID
   */
  async activateLicenseKey(licenseKey, instanceName) {
    const response = await fetch(`${BASE_URL}/licenses/activate`, {
      method: 'POST',
      headers: {
        Accept: 'application/json',
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        license_key: licenseKey,
        instance_name: instanceName,
      }),
    });

    const data = await response.json();
    return {
      activated: data.activated,
      error: data.error,
      instance: data.instance,
      licenseKey: data.license_key,
    };
  }

  /**
   * Deactivate a license key instance
   * @param {string} licenseKey - The license key
   * @param {string} instanceId - The instance ID to deactivate
   * @returns {Promise<Object>} Deactivation result
   */
  async deactivateLicenseKey(licenseKey, instanceId) {
    const response = await fetch(`${BASE_URL}/licenses/deactivate`, {
      method: 'POST',
      headers: {
        Accept: 'application/json',
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        license_key: licenseKey,
        instance_id: instanceId,
      }),
    });

    const data = await response.json();
    return {
      deactivated: data.deactivated,
      error: data.error,
    };
  }

  // ============================================================
  // CUSTOMERS
  // ============================================================

  /**
   * Get customer by email
   * @param {string} email - Customer email
   * @returns {Promise<Object|null>} Customer object or null
   */
  async getCustomerByEmail(email) {
    const { data } = await this.request(
      `/customers?filter[email]=${encodeURIComponent(email)}`
    );
    return data[0] || null;
  }

  /**
   * Get a single customer
   * @param {string} customerId - Customer ID
   * @returns {Promise<Object>} Customer object
   */
  async getCustomer(customerId) {
    const { data } = await this.request(`/customers/${customerId}`);
    return data;
  }

  // ============================================================
  // ORDERS
  // ============================================================

  /**
   * List orders
   * @param {Object} filters - Optional filters
   * @param {string} filters.storeId - Filter by store ID
   * @param {string} filters.userEmail - Filter by user email
   * @returns {Promise<Array>} Array of orders
   */
  async getOrders(filters = {}) {
    const params = new URLSearchParams();
    if (filters.storeId) params.set('filter[store_id]', filters.storeId);
    if (filters.userEmail) params.set('filter[user_email]', filters.userEmail);

    const query = params.toString();
    const { data } = await this.request(`/orders${query ? `?${query}` : ''}`);
    return data;
  }

  /**
   * Get a single order
   * @param {string} orderId - Order ID
   * @returns {Promise<Object>} Order object
   */
  async getOrder(orderId) {
    const { data } = await this.request(`/orders/${orderId}`);
    return data;
  }

  // ============================================================
  // DISCOUNTS
  // ============================================================

  /**
   * Create a discount code
   * @param {Object} options - Discount options
   * @param {string} options.name - Discount name
   * @param {string} options.code - Discount code
   * @param {number} options.amount - Amount (cents if fixed, percentage if percent)
   * @param {string} options.type - 'fixed' or 'percent'
   * @param {string} options.storeId - Store ID (uses default if not provided)
   * @param {number} options.maxRedemptions - Max number of uses (0 = unlimited)
   * @param {string} options.expiresAt - Expiration date
   * @returns {Promise<Object>} Created discount
   */
  async createDiscount(options) {
    const actualStoreId = options.storeId || this.storeId;
    if (!actualStoreId) {
      throw new Error('createDiscount: storeId is required');
    }

    const { data } = await this.request('/discounts', {
      method: 'POST',
      body: JSON.stringify({
        data: {
          type: 'discounts',
          attributes: {
            name: options.name,
            code: options.code,
            amount: options.amount,
            amount_type: options.type,
            is_limited_redemptions: (options.maxRedemptions || 0) > 0,
            max_redemptions: options.maxRedemptions || 0,
            expires_at: options.expiresAt,
          },
          relationships: {
            store: {
              data: { type: 'stores', id: String(actualStoreId) },
            },
          },
        },
      }),
    });

    return data;
  }
}

// CommonJS exports
module.exports = { LemonSqueezyClient };

// Also support ES modules if needed
// export { LemonSqueezyClient };
