# Audit Lifecycle Router (SKILL.md)

This skill directs the AI agent through the complete lifecycle of auditing a Solana/Anchor smart contract. It coordinates static linting, formal verification checks, fuzz testing, and professional security report compilation.

---

## 🛠️ Callable Skill Interface (API)

AI Agents call the following tools programmatically to audit Solana programs:

1. **`auditor.static_check(source_path)`**: Runs the regex linter commands over Anchor code to locate missing signer, unchecked math, or unvalidated owner vulnerabilities.
2. **`auditor.formal_spec(source_path)`**: Defines mathematically valid invariants for token pools, vaults, or account states.
3. **`auditor.fuzz_setup(source_path)`**: Configures fuzz testing specifications matching the instructions under test.
4. **`auditor.generate_report(findings)`**: Compiles findings JSON into a standardized markdown audit report with severity scoring.

---

## 🧠 Progressive Loading & Context Decomposition

To optimize context and minimize token usage, the Audit Skill employs a **progressive loading framework** partitioned into four operational context layers:

```
[User Audit Request]
      ↓
[Layer 1: Static Linting] ➔ Load: skill/static-analysis.md & commands/run_linter.py
      ↓
[Layer 2: Invariant Spec] ➔ Load: skill/formal-verification.md
      ↓
[Layer 3: Fuzz Setup]     ➔ Load: skill/fuzz-testing.md
      ↓
[Layer 4: Report Compile] ➔ Load: skill/report-generator.md & commands/generate_report.py
```

### 🔹 Layer 1: Static Linting
- **Objective**: Scans source files using high-precision patterns to catch structural bugs immediately.
- **Reference Module**: [static-analysis.md](file:///c:/Users/kkune/Downloads/svvv/skill/static-analysis.md)

### 🔹 Layer 2: Invariant Specification
- **Objective**: Establishes high-level mathematical truths that must hold across all instructions.
- **Reference Module**: [formal-verification.md](file:///c:/Users/kkune/Downloads/svvv/skill/formal-verification.md)

### 🔹 Layer 3: Fuzz Testing Orchestration
- **Objective**: Generates test fixtures and defines arbitrary inputs to break invariants.
- **Reference Module**: [fuzz-testing.md](file:///c:/Users/kkune/Downloads/svvv/skill/fuzz-testing.md)

### 🔹 Layer 4: Security Report Generation
- **Objective**: Summarizes verified issues, severity metrics, and recommendations.
- **Reference Module**: [report-generator.md](file:///c:/Users/kkune/Downloads/svvv/skill/report-generator.md)
