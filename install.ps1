# Copies the ubee-design skill into your personal skill folders on Windows.
#   claude -> ~\.claude\skills  (Claude Code)
#   codex  -> ~\.agents\skills  (Codex, and Gemini CLI also reads it)
#   gemini -> ~\.gemini\skills  (Gemini CLI only; skip it if you installed "codex")
# Run from the repository root in PowerShell (default installs claude + codex):
#   powershell -ExecutionPolicy Bypass -File install.ps1
#   powershell -ExecutionPolicy Bypass -File install.ps1 gemini
param([string[]]$Tools = @("claude", "codex"))
$src = Join-Path $PSScriptRoot "skills\ubee-design"
foreach ($t in $Tools) {
  switch ($t) {
    "claude" { $dest = Join-Path $HOME ".claude\skills" }
    "codex"  { $dest = Join-Path $HOME ".agents\skills" }
    "gemini" { $dest = Join-Path $HOME ".gemini\skills" }
    default  { Write-Error "unknown tool: $t (use claude, codex or gemini)"; exit 1 }
  }
  New-Item -ItemType Directory -Force -Path $dest | Out-Null
  $target = Join-Path $dest "ubee-design"
  if (Test-Path $target) { Remove-Item -Recurse -Force $target }
  Copy-Item -Recurse $src $target
  Write-Host "installed ubee-design for $t in $target"
}
Write-Host "Restart your AI tool so it picks up the skill."
