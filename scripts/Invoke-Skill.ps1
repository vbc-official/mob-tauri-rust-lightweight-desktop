<#
.SYNOPSIS
PowerShell runner for standalone skill repository mob-tauri-rust-lightweight-desktop.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal', 'Playbook')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/mob-tauri-rust-lightweight-desktop'
)

$ErrorActionPreference = 'Stop'
$SkillId = '090'
$SkillSlug = 'mob-tauri-rust-lightweight-desktop'
$RepoUrl = 'https://github.com/vbc-official/mob-tauri-rust-lightweight-desktop.git'

$RequiredInputs = @(
    @{ Field = 'Tauri & Frontend Stack'; Detail = 'Tauri v2 version, Rust toolchain, and frontend framework (React, Svelte, Solid, Vue).' },
    @{ Field = 'Native Capabilities'; Detail = 'Tray icon, global shortcuts, filesystem dialogs, SQLite, or CLI sidecars.' },
    @{ Field = 'Target OS Matrix'; Detail = 'Windows (WebView2), macOS (WKWebView Universal), and Linux (WebKitGTK).' },
    @{ Field = 'Distribution Format'; Detail = 'MSI/NSIS, DMG/App bundle, AppImage/Deb, and signed updater JSON.' }
)
$Checklist = @(
    'Tauri v2 configuration with strict CSP and scoped capability JSONs.',
    'Async Rust commands with serializable error handling and typed TS invoke wrappers.',
    'Cross-platform path handling and updater signature configuration.',
    'Verified release builds on Windows, macOS, and Linux.'
)

$WorkflowSteps = @(
    @{ Step = 'Initialize Tauri v2 Project and Capabilities'; Actions = @('Configure tauri.conf.json with strict bundle identifier, CSP, and minimal window defaults.', 'Define explicit capability JSON files under src-tauri/capabilities/ scoping plugins to specific window labels.') },
    @{ Step = 'Design Typed Rust Commands and Managed State'; Actions = @('Implement #[tauri::command] async functions returning Result<T, AppError> where AppError implements Serialize.', 'Manage shared state with tauri::State<Arc<AppState>> using tokio::sync::Mutex or RwLock.') },
    @{ Step = 'Implement Streaming Events and Sidecars'; Actions = @('Use Tauri Channels or app.emit() for progress streams instead of polling commands.', 'Bundle external CLI binaries via externalBin with target-triple naming if needed.') },
    @{ Step = 'Handle Cross-Platform WebView Differences'; Actions = @('Test CSS, file drop, and keyboard shortcuts across WKWebView (macOS), WebView2 (Windows), and WebKitGTK (Linux).', 'Use tauri-plugin-fs and path resolvers (app_data_dir, app_config_dir) instead of hardcoded paths.') },
    @{ Step = 'Configure Signed Builds and Tauri Updater'; Actions = @('Set up tauri-plugin-updater with Minisign keypair verification for tamper-proof updates.', 'Build and test release installers via GitHub Actions matrix for macOS, Windows, and Linux.') }
)
$Rules = @(
    'Never hold a std::sync::Mutex guard across an .await point inside async Tauri commands; use tokio::sync::Mutex.',
    'Always return structured serializable error enums from commands instead of panicking with .unwrap().',
    'Scope filesystem plugin capabilities to explicit BaseDirectory paths (e.g., $APPDATA/**) rather than /**.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Building Lightweight Cross-Platform Desktop Apps with Tauri and Rust'
            Category = 'Mobile, Desktop & Extensions'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Playbook' {
        Write-Output "Playbook for $SkillSlug ($SkillId)"
        for ($i = 0; $i -lt $WorkflowSteps.Count; $i++) {
            Write-Output ("{0}. {1}" -f ($i + 1), $WorkflowSteps[$i].Step)
            foreach ($act in $WorkflowSteps[$i].Actions) { Write-Output "   - $act" }
        }
        Write-Output "Rules:"
        foreach ($r in $Rules) { Write-Output "  * $r" }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
