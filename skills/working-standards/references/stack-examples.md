# Stack examples

Use the examples that fit the installed stack and nearby code. Verify version-specific behavior when a decision depends on it.

## Rust

- Return `Result` for recoverable failures and propagate errors with `?`. Give library callers typed errors they can match on. Add context at application boundaries where a caller needs to know which operation failed. Reserve `unwrap` or `expect` for tests or genuine invariants.
- Borrow inputs as `&str` or `&[T]` when the function only needs to read from them. Transfer ownership when it serves a purpose, such as storing a value. Check whether a borrow or a tighter scope can remove a clone added just to satisfy the borrow checker.
- Use enums for states that carry different data, with exhaustive matches where appropriate. Follow the crate's async runtime if it uses one, and keep blocking work off its async executor. Use the workspace's formatting, Clippy, and test conventions.

## Next.js and shadcn/ui

- Reuse the app's shadcn/ui components, such as `Input`, `Button`, and `Dialog`, for patterns they already implement. Use shared variants and design tokens before copying utility classes into each call site.
- Use Next.js `Link` for internal navigation and `Image` for images that fit the framework's optimization model. In the App Router, keep server components as the default and scope `'use client'` to the interactive parts.

## SvelteKit

- Use file-based routes and server `load` for page data that needs server-only access. Use form actions for page form mutations and `use:enhance` when progressive enhancement is useful. Use regular anchors for navigation.

## Go

- Follow existing package boundaries. Pass `context.Context` through request-scoped work, check errors explicitly, and add operation context when returning them. Wrap with `%w` when callers should be able to inspect the cause. Use `gofmt` and the repo's test commands.

## Python

- Use the project's package layout and dependency tooling. Use `pathlib` for filesystem paths and context managers for resources that need closing. Catch specific exceptions where the caller can recover or add context, and keep imports free of script-style work.
