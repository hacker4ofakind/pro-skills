# Security failures to sweep

Start with common failures relevant to the surface. Follow the actual trust boundaries for analogous threats and additional exposure or unauthorized actions specific to the design. Identify the existing mitigation or missing control and the specific consequence.

## Identity and authorization

- **An OAuth callback establishes a session in the wrong account.** Verify that the framework binds transaction state and PKCE to the initiating browser, validates the callback and consumes transaction state once.
- **Federated login links by a mutable or unverified email claim.** Check stable identity and issuer binding, library-provided SAML validation where applicable, explicit account linking, and deterministic handling of Unicode and length limits without truncation collisions.
- **An unverified signup or email change reserves someone else's identity.** Check address verification, session handling after proof of ownership, and invalidation on password reset or privilege change.
- **One-time codes or reset links remain useful after use, expiry, or resend.** Check atomic consumption, expiration, session revocation, per-account and recipient quotas, and aggregate limits across batched API operations. Check whether public errors reveal account existence.
- **A guessed object ID exposes another user's records.** Check authorization on read, write, list and export paths, including related objects, files, views, service credentials and direct data APIs. Verify field projection as well as row permissions.
- **A role, price, quantity or entitlement supplied by the client becomes authoritative.** Verify approved writable fields and trusted calculation on the server. Check admin routes independently from UI visibility, including direct routes, proxy integrations and default role assignment.
- **An unverified payment event grants paid access.** Verify provider signatures and event identity before changing state. Check deduplication, provider account/resource ownership, and authoritative price, quantity and currency.
- **A forwarded identity header replaces an authenticated session.** Check which service may set identity or client-address headers, and verify the backend's native authentication requirements.

## Rendering, files, requests and sessions

- **A saved name, comment, Markdown field or SVG executes in someone else's browser.** Review every rendering context, including admin tools and previews. Check output encoding and sanitizer configuration where rich content is supported.
- **A raw field crosses into SQL, a shell, a template or an XML parser as instructions.** Check parameter binding, safe APIs, template context isolation, parser size limits and disabled external entities. Check that untrusted objects cannot mutate shared prototypes.
- **An uploaded file becomes executable or readable by the wrong account.** Verify content validation, size and expansion limits, processing isolation, download authorization, and serving origin. Check that normalized paths and symlinks cannot escape the assigned directory.
- **A user-supplied URL lets a server contact a private service.** Check destination policy across redirects and DNS resolution for outbound URLs, including preview and import features. Use approved origins for app redirects and reset links.
- **The proxy and origin disagree about request boundaries, or a shared cache serves someone else's response.** Verify compatible parsing and header handling, cache identity/variant boundaries, and isolation of private or authenticated responses.
- **Cookie-authenticated requests, WebSockets or embedded screens accept an unintended origin.** Check CSRF protection, origin validation, CORS credential policy, framing rules, and authorization during WebSocket use. Verify HTTPS and relevant security headers.
- **Tokens remain exposed through browser storage, logs, URLs or cleartext transport.** Check cookie flags where applicable, lifetime and revocation, sensitive logging, secure random generation, approved password hashing and vetted token verification with fixed algorithm policy.
- **JWT verification accepts an unexpected algorithm or signing key.** Pin the trusted algorithms, issuers, audiences and keys for each token type. Check that authentication fails closed on unknown keys and invalid signatures.
- **Token verification leaks information through timing or decryption errors.** Use vetted, constant-time comparison where required and authenticated encryption for sensitive cookies. Keep externally visible failure behavior uniform.

## Abuse and operations

- **Public reset, invite, contact, share or AI endpoints exhaust someone else's inbox or the application's budget.** Check requester, recipient and account limits, burst and sustained budgets, monitoring, and trusted proxy attribution. Check costly payload, protocol and concurrency limits.
- **The service stalls on pathological regular expressions, decompression or stream cancellation.** Check bounded validation and expansion, timeouts, supported edge/proxy updates and limits on protocol work. For HTTP/2, verify stream reset handling at the component that terminates the connection.
- **One signup blocks an entire shared IP, or one promo claim can be spent twice.** Check abuse signals, false positives and a recovery path. Require a durable limit or uniqueness guarantee for benefits with monetary value.
- **A user-controlled display name becomes a trusted-looking link in mail.** Check context-safe rendering and client linkification, verified address changes, unsubscribe token scope, delivery monitoring and domain authentication.
- **Credentials, internal source or sensitive data ship in public artifacts.** Inspect build outputs, static assets, repository history exposure, source maps, logs and errors. Verify least-privilege app credentials, key restrictions, rotation paths and admin MFA.
- **An abandoned hostname or third-party script remains trusted.** Check dangling DNS after service removal, supply-chain ownership and integrity, and affected dependency versions. For native releases, check update signing and authenticated local IPC.
- **An assistant treats documents or web content as authorized instructions.** Check tool and data access against authenticated user intent, and verify that model output cannot directly authorize privileged actions or disclose protected data.
- **Backups exist but cannot restore data after loss.** Verify restore evidence, access boundaries, recovery scope and retention. Check applicable encryption and minimization requirements.
