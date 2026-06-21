# Solana Security Rules & Vulnerability Lints

This document outlines the security rules and checks that the AI agent must enforce when auditing Solana/Anchor smart contracts.

---

## 🚨 Critical Security Lint Rules

### SEC-01: Account Owner Verification
- **Vulnerability**: Failing to verify that an incoming account is owned by the expected program.
- **Rule**: Every account passed to the program must have its owner checked, either via Anchor attributes (`#[account(owner = ...)]`) or manually inside the instruction body:
  ```rust
  if *ctx.accounts.user_account.owner != expected_program_id {
      return err!(ErrorCode::InvalidAccountOwner);
  }
  ```

### SEC-02: Missing PDA Derivation Check
- **Vulnerability**: Accepting a user-supplied account key as a PDA without validating that the PDA is derived from the correct seeds.
- **Rule**: Always derive the PDA seeds programmatically and check against the input key, or use Anchor's seeds constraint:
  ```rust
  // Anchor automated check
  #[account(seeds = [b"user-state", user.key().as_ref()], bump)]
  pub user_state: Account<'info, UserState>,
  ```

### SEC-03: Integer Overflows & Underflows
- **Vulnerability**: Arithmetic operations wrapping around, causing balance increases or state corruption.
- **Rule**: Use Rust standard math methods (`checked_add`, `checked_sub`, `checked_mul`, `checked_div`) for all financial operations. Never use raw operators (`+`, `-`, `*`, `/`) unless explicitly bounded by invariant validations.

### SEC-04: Missing Signer Verification
- **Vulnerability**: Modifying user state without checking if the user authorized (signed) the transaction.
- **Rule**: Ensure the target signer account is defined as `Signer<'info>` in Anchor, or manually validated:
  ```rust
  if !ctx.accounts.authority.is_signer {
      return err!(ErrorCode::MissingRequiredSignature);
  }
  ```

### SEC-05: Missing Arbitrary CPI Checks
- **Vulnerability**: Executing Cross-Program Invocations (CPI) targeting an arbitrary program address supplied by the user.
- **Rule**: Restrict CPI targets to hardcoded program addresses or check input program IDs against known registries.
