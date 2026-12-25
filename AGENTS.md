# Software quality and release policy

Follow the Royal RS / Rycefield software quality standard (https://github.com/ramatladi/rycefield/pull/7, portfolio standard under review). Preserve stricter and repository-specific instructions.

- Prefer Vitest for new JavaScript or TypeScript business logic; use Cloudflare Workers-compatible Vitest execution for bindings, Playwright for browser flows, and existing language-native tooling when appropriate. Do not replace effective tests with redundant frameworks.
- Require relevant regression and negative tests for each change, including critical business logic, identity, authorization, tenant boundary, error, retry and idempotency paths where applicable.
- Use committed dependency locks and reproducible installs. Target zero unresolved high or critical findings; document, scope and review any owner-approved exception, and never suppress failures merely to pass CI.
- Target 85% branch coverage of identified critical business logic and all enumerated critical workflows; measure coverage before claiming achievement. Add contract, accessibility, performance, security and mutation evidence proportionate to risk.
- Keep DEV, UAT and PROD separate. Use synthetic fixtures and isolated runtimes, not live users, production credentials, real customer or patient records, or actual publishing. Do not promote a QA branch or bypass release controls. Retain test evidence and require passing checks before promotion.

## Repository-specific implementation

Add offline synthetic checksum, source lock and archive-member safety tests. This is a public-data release repository; real edition rebuilds remain separate. Existing tests are not evidence of complete compliance with the portfolio standard.
