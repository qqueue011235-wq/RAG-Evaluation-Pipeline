# Acme API Rate Limits & Quotas

The default rate limit for the v2 REST endpoint is 120 requests per minute per API key. Burst traffic up to 200 requests per minute is permitted for up to 10 seconds before HTTP 429 errors are returned.

Enterprise tier accounts receive a dedicated quota of 1,500 requests per minute and can request custom concurrency limits through their account manager.

Webhook delivery retries use exponential backoff starting at 5 seconds, with a maximum of 6 retry attempts over 24 hours.
