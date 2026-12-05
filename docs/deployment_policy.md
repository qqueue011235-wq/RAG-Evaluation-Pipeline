# Production Deployment & Rollback Policy

Production deployments are restricted to Monday through Thursday between 09:00 and 16:00 UTC. Friday deployments require explicit sign-off from an engineering director.

Every release must pass automated integration tests and maintain an error rate below 0.5% during the 15-minute canary rollout stage.

If latency p99 exceeds 450ms for more than 3 consecutive minutes post-deploy, the on-call engineer must trigger an immediate automated rollback using `acme-cli rollback --prod`.
