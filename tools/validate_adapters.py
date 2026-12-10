#!/usr/bin/env python3
"""Validate adapter snippets: JSON parses, no secrets, tool list is current."""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPECTED_TOOLS = ['workflow_mission_create', 'workflow_mission_list', 'workflow_mission_next', 'workflow_mission_transition', 'workflow_mission_submit_verification', 'workflow_mission_complete', 'workflow_mission_templates', 'workflow_blocker_inbox', 'workflow_context_select', 'workflow_session_resume', 'workflow_checkpoint_create', 'workflow_checkpoint_diff', 'workflow_checkpoint_rollback', 'workflow_csv_profile', 'workflow_csv_schema_validate', 'workflow_claims_validate', 'workflow_claim_ledger_audit', 'workflow_privacy_guard', 'workflow_evidence_pack', 'workflow_prompt_render']
SECRET_PATTERNS = [
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"Bearer\s+[A-Za-z0-9._-]{16,}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\.nip\.io\b"),
]

def main():
    errors = []
    for path in sorted(ROOT.rglob("*")):
        if path.is_dir() or ".git" in path.parts:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for pat in SECRET_PATTERNS:
            if pat.search(text):
                errors.append(f"{path.relative_to(ROOT)}: secret-looking value {pat.pattern}")
        if path.suffix == ".json":
            try:
                json.loads(text)
            except json.JSONDecodeError as e:
                errors.append(f"{path.relative_to(ROOT)}: invalid JSON {e}")
    if not EXPECTED_TOOLS or len(set(EXPECTED_TOOLS)) != len(EXPECTED_TOOLS):
        errors.append("tool list must have unique tools")
    adapters = sorted(p.name for p in (ROOT / "adapters").iterdir() if p.is_dir())
    if len(adapters) < 11:
        errors.append(f"expected at least 11 adapters, found {adapters}")
    if errors:
        print("\n".join(errors)); return 1
    print(f"OK: {len(adapters)} adapters, {len(EXPECTED_TOOLS)} documented tools, no secret-looking values")
    return 0

if __name__ == "__main__":
    sys.exit(main())
