# Solana Static Analysis & Linting Guidelines

This guide details how to perform static checks on Solana Anchor programs.

---

## 🔍 Key Structural Vulnerabilities

### 1. Missing Signer Verification (SEC-04)
Always ensure that instructions modifying sensitive account states verify that the authority account is a signer.
- **Good (Anchor)**:
  ```rust
  #[derive(Accounts)]
  pub struct UpdateConfig<'info> {
      #[account(mut, has_one = authority)]
      pub config: Account<'info, ProgramConfig>,
      pub authority: Signer<'info>, // Implicitly verified as signer
  }
  ```
- **Bad (Unchecked)**:
  ```rust
  pub struct UpdateConfigUnchecked<'info> {
      pub config: AccountInfo<'info>, // Not checked!
      pub authority: AccountInfo<'info>, // Not checked!
  }
  ```

### 2. Unchecked Math (SEC-03)
Anchor programs executing raw arithmetic risk integer overflow/underflow, which leads to balance manipulation.
- **Remediation**: Use `checked_add`, `checked_sub`, `checked_mul`, `checked_div`.

### 3. Owner Verification (SEC-01)
Verify that any parsed accounts belong to your program or expected system programs to prevent fake state injection.
- **Anchor check**: Use `Account<'info, T>` instead of raw `AccountInfo<'info>`.

---

## 🛠️ Running the Linter Command

To scan Anchor source directories for these issues, run:
```bash
python commands/run_linter.py <path_to_rust_file>
```
