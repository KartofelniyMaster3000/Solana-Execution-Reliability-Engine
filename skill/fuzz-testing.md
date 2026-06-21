# Solana Fuzz Testing Guidelines (Trident Framework)

Fuzz testing executes random inputs against a set of instructions to find input sequences that break program invariants.

---

## 🔱 Integrating Trident

Trident is a Solana fuzzing framework that enables stateful property-based testing.

### 1. Fuzz Target Initialization
To initialize Trident inside your Anchor repository:
```bash
trident init
```
This scaffolds a `trident-tests` directory containing fuzzer configuration templates.

### 2. Specifying Instructions
Define the instructions to be fuzzed in the generator template:
```rust
#[derive(Copy, Clone, Debug)]
pub enum FuzzInstruction {
    Deposit,
    Withdraw,
    HarvestRewards,
}
```

### 3. Implementing Invariant Checkers
Validate invariants at the end of every fuzz cycle:
```rust
fn check_invariants(&self, pre_state: &State, post_state: &State) {
    assert!(post_state.vault_balance >= post_state.total_deposited);
}
```
If an invariant fails, Trident halts and outputs the exact instruction sequence and seeds needed to reproduce the crash.
