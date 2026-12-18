import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
