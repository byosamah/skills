/**
 * Lemon Squeezy Webhook Signature Verification
 *
 * This script provides a reusable function to verify webhook signatures
 * from Lemon Squeezy. Copy this into your project or use as reference.
 *
 * Usage:
 *   const { verifyWebhookSignature } = require('./verify-webhook');
 *
 *   // In your webhook handler:
 *   const isValid = verifyWebhookSignature(rawBody, signature, secret);
 *   if (!isValid) {
 *     return res.status(401).json({ error: 'Invalid signature' });
 *   }
 *
 * IMPORTANT:
 *   - Use the RAW request body (string), not parsed JSON
 *   - Get signature from 'x-signature' header
 *   - Get secret from Lemon Squeezy dashboard: Settings → Webhooks → your webhook
 */

const crypto = require('crypto');

/**
 * Verify a Lemon Squeezy webhook signature
 *
 * @param {string} rawBody - The raw request body as a string (NOT parsed JSON)
 * @param {string} signature - The value of the 'x-signature' header
 * @param {string} secret - Your webhook signing secret from Lemon Squeezy
 * @returns {boolean} - True if signature is valid, false otherwise
 *
 * @example
 * // Express.js with raw body
 * app.post('/webhook', express.raw({ type: 'application/json' }), (req, res) => {
 *   const isValid = verifyWebhookSignature(
 *     req.body.toString(),
 *     req.headers['x-signature'],
 *     process.env.LEMON_SQUEEZY_WEBHOOK_SECRET
 *   );
 * });
 *
 * @example
 * // Next.js App Router
 * export async function POST(request) {
 *   const rawBody = await request.text();
 *   const signature = request.headers.get('x-signature');
 *   const isValid = verifyWebhookSignature(rawBody, signature, process.env.LEMON_SQUEEZY_WEBHOOK_SECRET);
 * }
 */
function verifyWebhookSignature(rawBody, signature, secret) {
  // Validate inputs
  if (!rawBody || typeof rawBody !== 'string') {
    console.error('verifyWebhookSignature: rawBody must be a non-empty string');
    return false;
  }

  if (!secret) {
    console.error('verifyWebhookSignature: secret is required');
    return false;
  }

  // Create HMAC-SHA256 hash of the raw body using the secret
  const hmac = crypto.createHmac('sha256', secret);
  const digest = Buffer.from(hmac.update(rawBody).digest('hex'), 'utf8');

  // Convert the header signature to a buffer
  const headerSignature = Buffer.from(signature || '', 'utf8');

  // Use timing-safe comparison to prevent timing attacks
  try {
    return crypto.timingSafeEqual(digest, headerSignature);
  } catch (error) {
    // timingSafeEqual throws if buffers have different lengths
    return false;
  }
}

/**
 * Express.js middleware for webhook verification
 *
 * @param {string} secret - Your webhook signing secret
 * @returns {Function} Express middleware function
 *
 * @example
 * const webhookMiddleware = createWebhookMiddleware(process.env.LEMON_SQUEEZY_WEBHOOK_SECRET);
 * app.post('/webhook', express.raw({ type: 'application/json' }), webhookMiddleware, (req, res) => {
 *   // Signature already verified, req.body is parsed JSON
 *   const event = req.body;
 * });
 */
function createWebhookMiddleware(secret) {
  return (req, res, next) => {
    const signature = req.headers['x-signature'];
    const rawBody = req.body.toString();

    if (!verifyWebhookSignature(rawBody, signature, secret)) {
      return res.status(401).json({ error: 'Invalid webhook signature' });
    }

    // Parse the body for convenience
    try {
      req.body = JSON.parse(rawBody);
    } catch (error) {
      return res.status(400).json({ error: 'Invalid JSON body' });
    }

    next();
  };
}

// CommonJS exports
module.exports = {
  verifyWebhookSignature,
  createWebhookMiddleware
};

// Also support ES modules if needed
// export { verifyWebhookSignature, createWebhookMiddleware };

// ============================================================
// STANDALONE TEST (run: node verify-webhook.js test)
// ============================================================
if (require.main === module && process.argv[2] === 'test') {
  console.log('Running verification test...\n');

  // Test data
  const testSecret = 'test_secret_123';
  const testBody = '{"event": "test"}';

  // Generate valid signature
  const hmac = crypto.createHmac('sha256', testSecret);
  const validSignature = hmac.update(testBody).digest('hex');

  // Test cases
  const tests = [
    {
      name: 'Valid signature',
      rawBody: testBody,
      signature: validSignature,
      secret: testSecret,
      expected: true
    },
    {
      name: 'Invalid signature',
      rawBody: testBody,
      signature: 'wrong_signature',
      secret: testSecret,
      expected: false
    },
    {
      name: 'Modified body',
      rawBody: '{"event": "modified"}',
      signature: validSignature,
      secret: testSecret,
      expected: false
    },
    {
      name: 'Empty signature',
      rawBody: testBody,
      signature: '',
      secret: testSecret,
      expected: false
    }
  ];

  let passed = 0;
  tests.forEach(test => {
    const result = verifyWebhookSignature(test.rawBody, test.signature, test.secret);
    const status = result === test.expected ? 'PASS' : 'FAIL';
    console.log(`${status}: ${test.name}`);
    if (result === test.expected) passed++;
  });

  console.log(`\n${passed}/${tests.length} tests passed`);
}
