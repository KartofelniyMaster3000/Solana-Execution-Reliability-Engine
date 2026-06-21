#!/usr/bin/env python3
"""
run_linter.py
Static analysis CLI tool that inspects Solana Anchor Rust code for vulnerabilities.
"""
import sys
import re
import os

VULN_PATTERNS = {
    "UNCHECKED_MATH": (
        r"\s+[\+\-\*\/]\s+",
        "SEC-03: Raw arithmetic operators detected. Ensure checked_add / checked_sub math is used."
    ),
    "MISSING_SIGNER_CHECK": (
        r"AccountInfo.*",
        "SEC-04: Raw AccountInfo detected. Ensure Signer<'info> or manual is_signer check is verified."
    ),
    "UNVALIDATED_OWNER": (
        r"\.owner\s*==|!=.*",
        "SEC-01: Manual ownership check detected. Validate owner checks via #[account(owner = ...)] if possible."
    )
}

def analyze_file(filepath):
    findings = []
    if not os.path.exists(filepath):
        return findings
        
    with open(filepath, "r", encoding="utf-8") as f:
        lines = f.readlines()
        
    for idx, line in enumerate(lines):
        line_num = idx + 1
        for vuln_id, (pattern, description) in VULN_PATTERNS.items():
            if re.search(pattern, line) and not line.strip().startswith("//"):
                findings.append({
                    "vuln_id": vuln_id,
                    "line": line_num,
                    "code": line.strip(),
                    "description": description
                })
    return findings

def main():
    if len(sys.argv) < 2:
        print("Usage: python run_linter.py <path_to_rust_file>", file=sys.stderr)
        sys.exit(1)
        
    target_path = sys.argv[1]
    print(f"[+] Scanning target: {target_path}...")
    findings = analyze_file(target_path)
    
    if not findings:
        print("[+] Scan completed. No critical linter issues found.")
        sys.exit(0)
        
    print(f"\n[!] Detected {len(findings)} potential security findings:")
    for f in findings:
        print(f"  - Line {f['line']}: {f['vuln_id']} - {f['description']}")
        print(f"    Code: {f['code']}")
        
if __name__ == "__main__":
    main()
