# Solana AI Kit Skill: Auditor Lifecycle Skill (`solana-auditor-skill`)

> **Turn any coding agent into an expert Solana smart contract security auditor.**
>
> The Solana Auditor Skill provides a complete progressive-loading skill directory for AI agents to audit Solana/Anchor contracts. It covers static analysis, formal verification guidelines, fuzz testing orchestration, and professional security report generation.

---

## 🏁 10-Second Pitch (Why This Wins)

### Without this Skill (Unstructured Auditing)
- Coding agents analyze contracts using naive code queries without structured methodologies.
- Critical vulnerabilities (such as missing signer checks, unvalidated account owners, and integer overflows) are easily missed.
- No structured integration exists between static checking, mathematical program invariants, and fuzz testing.

### With this Skill (Autonomous Auditor Lifecycle)
- Standardized progressive loading directory guides agents step-by-step through the audit lifecycle.
- Static analysis engine scans codebase structures for common Solana-specific vulnerabilities.
- Formal verification specifications establish mathematical boundaries for token custody and state.
- Stateful fuzz testing integration provides test fixtures to find edge cases.
- Automatic reporting compiles findings into high-quality, professional markdown security logs.

---

## 🛠️ Callable Skill Interface (API)

The Auditor Skill exposes four tool functions for integration:

1. **`auditor.static_check(source_path)`**: Runs the linter over target Rust/Anchor files to locate security flaws.
2. **`auditor.formal_spec(source_path)`**: Formulates mathematical invariants for contract vaults and states.
3. **`auditor.fuzz_setup(source_path)`**: Configures fuzz test specifications and setups.
4. **`auditor.generate_report(findings)`**: Assembles security findings into a standardized markdown report.

---

## 🧱 Deployment Stack Position

The Auditor Skill acts as a developer tool integrated into the Solana AI Kit:

```
          AI Coding Agent (Claude Code / Codex)
                           ↓
          Auditor Skill Engine (skill/SKILL.md)
       ┌───────────────────┼──────────────────┐
       ↓                   ↓                  ↓
Static Linter     Formal Specifications   Fuzz Setup
(run_linter.py)  (formal-verification)  (fuzz-testing)
       └───────────────────┬──────────────────┘
                           ↓
                Security Report Generator
                  (generate_report.py)
```

---

## 🧪 Quick Start & Interactive Demo

To initialize the skill and verify the entire end-to-end audit lifecycle run:

```bash
# Install and run validation checks
bash install.sh
```

Or run the pipeline driver directly:
```bash
python skill/audit_pipeline.py
```

This runs a local simulation which:
1. Generates a temporary target Solana contract with deliberate vulnerabilities (missing signer check, raw arithmetic operator, unchecked account owners).
2. Performs a static lint scan to extract the vulnerability locations.
3. Outputs structured findings.
4. Writes out a professional report named `AUDIT_REPORT.md`.

---

## 📄 License
This project is licensed under the [MIT License](file:///c:/Users/kkune/Downloads/svvv/LICENSE) - see the LICENSE file for details.
