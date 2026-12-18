#!/usr/bin/env python3
"""Python runner and input validator for mob-tauri-rust-lightweight-desktop."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "090",
  "slug": "mob-tauri-rust-lightweight-desktop",
  "title": "Building Lightweight Cross-Platform Desktop Apps with Tauri and Rust",
  "description": "Architects small-footprint, memory-efficient desktop applications with Tauri v2, Rust async commands, capability-based permissions, and native OS integrations.",
  "category": "Mobile, Desktop & Extensions",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Tauri & Frontend Stack",
      "detail": "Tauri v2 version, Rust toolchain, and frontend framework (React, Svelte, Solid, Vue)."
    },
    {
      "field": "Native Capabilities",
      "detail": "Tray icon, global shortcuts, filesystem dialogs, SQLite, or CLI sidecars."
    },
    {
      "field": "Target OS Matrix",
      "detail": "Windows (WebView2), macOS (WKWebView Universal), and Linux (WebKitGTK)."
    },
    {
      "field": "Distribution Format",
      "detail": "MSI/NSIS, DMG/App bundle, AppImage/Deb, and signed updater JSON."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Initialize Tauri v2 Project and Capabilities",
      "actions": [
        "Configure tauri.conf.json with strict bundle identifier, CSP, and minimal window defaults.",
        "Define explicit capability JSON files under src-tauri/capabilities/ scoping plugins to specific window labels."
      ]
    },
    {
      "stepTitle": "Design Typed Rust Commands and Managed State",
      "actions": [
        "Implement #[tauri::command] async functions returning Result<T, AppError> where AppError implements Serialize.",
        "Manage shared state with tauri::State<Arc<AppState>> using tokio::sync::Mutex or RwLock."
      ]
    },
    {
      "stepTitle": "Implement Streaming Events and Sidecars",
      "actions": [
        "Use Tauri Channels or app.emit() for progress streams instead of polling commands.",
        "Bundle external CLI binaries via externalBin with target-triple naming if needed."
      ]
    },
    {
      "stepTitle": "Handle Cross-Platform WebView Differences",
      "actions": [
        "Test CSS, file drop, and keyboard shortcuts across WKWebView (macOS), WebView2 (Windows), and WebKitGTK (Linux).",
        "Use tauri-plugin-fs and path resolvers (app_data_dir, app_config_dir) instead of hardcoded paths."
      ]
    },
    {
      "stepTitle": "Configure Signed Builds and Tauri Updater",
      "actions": [
        "Set up tauri-plugin-updater with Minisign keypair verification for tamper-proof updates.",
        "Build and test release installers via GitHub Actions matrix for macOS, Windows, and Linux."
      ]
    }
  ],
  "rules": [
    "Never hold a std::sync::Mutex guard across an .await point inside async Tauri commands; use tokio::sync::Mutex.",
    "Always return structured serializable error enums from commands instead of panicking with .unwrap().",
    "Scope filesystem plugin capabilities to explicit BaseDirectory paths (e.g., $APPDATA/**) rather than /**."
  ],
  "pitfalls": [
    "Writing synchronous blocking I/O in sync #[tauri::command] functions, blocking the main thread on some platforms.",
    "Assuming WebKitGTK on Linux supports identical CSS/WebGL features as Chromium WebView2 on Windows.",
    "Forgetting to generate or include target-triple suffixes on sidecar binaries."
  ],
  "checklist": [
    "Tauri v2 configuration with strict CSP and scoped capability JSONs.",
    "Async Rust commands with serializable error handling and typed TS invoke wrappers.",
    "Cross-platform path handling and updater signature configuration.",
    "Verified release builds on Windows, macOS, and Linux."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
