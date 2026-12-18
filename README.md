# Building Lightweight Cross-Platform Desktop Apps with Tauri and Rust (Xây dựng Ứng dụng Desktop Đa nền tảng Nhẹ với Tauri và Rust)

> **Category / Danh mục:** Mobile, Desktop & Extensions | **Repository:** `vbc-official/mob-tauri-rust-lightweight-desktop` | **License:** MIT

- **EN:** Architects small-footprint, memory-efficient desktop applications with Tauri v2, Rust async commands, capability-based permissions, and native OS integrations.
- **VI:** **Xây dựng Ứng dụng Desktop Đa nền tảng Nhẹ với Tauri và Rust** - Kiến trúc ứng dụng desktop gọn nhẹ, tối ưu RAM bằng Tauri v2, các lệnh async bằng Rust, phân quyền theo capability và tích hợp hệ điều hành gốc.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Building Lightweight Cross-Platform Desktop Apps with Tauri and Rust** (**Xây dựng Ứng dụng Desktop Đa nền tảng Nhẹ với Tauri và Rust**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Building a cross-platform desktop app where binary size (< 15 MB) and low RAM usage matter.
- Migrating heavy Electron utilities to Tauri v2 with a Rust backend.
- Designing safe Rust-to-frontend IPC commands, state management, and sidecar binaries.

**Sample Prompts (EN / VI):**
- *"Use `mob-tauri-rust-lightweight-desktop` to execute Building Lightweight Cross-Platform Desktop Apps with Tauri and Rust for my current project."*
- *"Áp dụng skill `mob-tauri-rust-lightweight-desktop` (Xây dựng Ứng dụng Desktop Đa nền tảng Nhẹ với Tauri và Rust) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Building Lightweight Cross-Platform Desktop Apps with Tauri and Rust."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Keep heavy CPU, filesystem, and SQLite/crypto operations in Rust commands rather than the WebView JS thread.
- Use Tauri v2 capability files to grant fine-grained, per-window plugin permissions.
- Use tauri::async_runtime and non-blocking async commands so the UI never freezes.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Tauri & Frontend Stack** | Tauri v2 version, Rust toolchain, and frontend framework (React, Svelte, Solid, Vue). |
| **Native Capabilities** | Tray icon, global shortcuts, filesystem dialogs, SQLite, or CLI sidecars. |
| **Target OS Matrix** | Windows (WebView2), macOS (WKWebView Universal), and Linux (WebKitGTK). |
| **Distribution Format** | MSI/NSIS, DMG/App bundle, AppImage/Deb, and signed updater JSON. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Tauri & Frontend Stack": "<Tauri v2 version, Rust toolchain, and frontend f>",
  "Native Capabilities": "<Tray icon, global shortcuts, filesystem dialogs,>",
  "Target OS Matrix": "<Windows (WebView2), macOS (WKWebView Universal),>",
  "Distribution Format": "<MSI/NSIS, DMG/App bundle, AppImage/Deb, and sign>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Initialize Tauri v2 Project and Capabilities
  - Configure tauri.conf.json with strict bundle identifier, CSP, and minimal window defaults.
  - Define explicit capability JSON files under src-tauri/capabilities/ scoping plugins to specific window labels.

### Step 2: Design Typed Rust Commands and Managed State
  - Implement #[tauri::command] async functions returning Result<T, AppError> where AppError implements Serialize.
  - Manage shared state with tauri::State<Arc<AppState>> using tokio::sync::Mutex or RwLock.

### Step 3: Implement Streaming Events and Sidecars
  - Use Tauri Channels or app.emit() for progress streams instead of polling commands.
  - Bundle external CLI binaries via externalBin with target-triple naming if needed.

### Step 4: Handle Cross-Platform WebView Differences
  - Test CSS, file drop, and keyboard shortcuts across WKWebView (macOS), WebView2 (Windows), and WebKitGTK (Linux).
  - Use tauri-plugin-fs and path resolvers (app_data_dir, app_config_dir) instead of hardcoded paths.

### Step 5: Configure Signed Builds and Tauri Updater
  - Set up tauri-plugin-updater with Minisign keypair verification for tamper-proof updates.
  - Build and test release installers via GitHub Actions matrix for macOS, Windows, and Linux.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Never hold a std::sync::Mutex guard across an .await point inside async Tauri commands; use tokio::sync::Mutex.
- Always return structured serializable error enums from commands instead of panicking with .unwrap().
- Scope filesystem plugin capabilities to explicit BaseDirectory paths (e.g., $APPDATA/**) rather than /**.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Writing synchronous blocking I/O in sync #[tauri::command] functions, blocking the main thread on some platforms.
- [!] Assuming WebKitGTK on Linux supports identical CSS/WebGL features as Chromium WebView2 on Windows.
- [!] Forgetting to generate or include target-triple suffixes on sidecar binaries.

### Verification Checklist
- [ ] Tauri v2 configuration with strict CSP and scoped capability JSONs.
- [ ] Async Rust commands with serializable error handling and typed TS invoke wrappers.
- [ ] Cross-platform path handling and updater signature configuration.
- [ ] Verified release builds on Windows, macOS, and Linux.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/mob-tauri-rust-lightweight-desktop.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\mob-tauri-rust-lightweight-desktop` (Windows) or `~/.gemini/config/plugins/mob-tauri-rust-lightweight-desktop` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/mob-tauri-rust-lightweight-desktop/` into `.agents/skills/mob-tauri-rust-lightweight-desktop` or `.claude/skills/mob-tauri-rust-lightweight-desktop`.

### Repository Layout / Cấu trúc tệp
```text
mob-tauri-rust-lightweight-desktop/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/mob-tauri-rust-lightweight-desktop/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
