# Authentication & Token Rotation

All requests to the Acme API must include a bearer token in the `Authorization` header. Standard API keys expire automatically after 90 days unless configured as non-expiring service tokens.

To rotate a compromised key without downtime, generate a secondary key in the developer dashboard. Both keys remain active during a 24-hour grace period before the old key is permanently revoked.

OAuth 2.0 client credentials are required for multi-tenant integrations accessing user-scoped resources.
