# Solana Security Report Generation

Once the static analysis, formal reviews, and fuzzing phases are complete, findings must be aggregated into a professional-grade audit report.

---

## 📊 Severity Metrics & Taxonomy

Each vulnerability is classified based on impact and exploitability:

| Severity | Criteria |
| :--- | :--- |
| **CRITICAL** | Direct theft of user funds, freeze-state lockup, or unauthorized privilege escalation. |
| **HIGH** | Significant loss of yield, bypass of lockup periods, or oracle manipulation. |
| **MEDIUM** | Improper error handling, code path reversions, or medium-severity frontrun vectors. |
| **LOW** | Minor code inconsistencies, redundant state variables, or gas/compute limit overhead. |

---

## 🛠️ Generating Reports via CLI

To compile parsed linter logs into a clean, formatted Markdown report, use the report generator utility:
```bash
python commands/generate_report.py <findings_json_file> <output_md_file>
```
The input findings JSON should have the following structure:
```json
[
  {
    "vuln_id": "UNCHECKED_MATH",
    "line": 42,
    "code": "let total = balance + deposit;",
    "description": "SEC-03: Raw arithmetic operators detected."
  }
]
```
