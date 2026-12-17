$ErrorActionPreference = "Stop"
$Repo = "mobiledevloperlab/nimoteshot-skills"
$env:DISABLE_TELEMETRY = "1"
if (-not (Get-Command npx -ErrorAction SilentlyContinue)) {
  throw "Node.js 22+ with npx is required for the skills CLI."
}
Write-Host "Installing the NimoteShot Agent Skill for Claude Code, Codex, and Cursor..."
npx --yes skills@latest add $Repo --skill nimoteshot --global `
  --agent claude-code --agent codex --agent cursor --copy --yes
if (Get-Command codex -ErrorAction SilentlyContinue) {
  try { codex mcp get apify *> $null } catch {
    codex mcp add apify --url "https://mcp.apify.com/?client=nimoteshot+skill" | Out-Null
  }
}
if (Get-Command claude -ErrorAction SilentlyContinue) {
  try { claude plugin marketplace add $Repo *> $null } catch {}
  try { claude plugin install nimoteshot@nimoteshot-skills *> $null } catch {}
}
$cursorDir = Join-Path $HOME ".cursor"
$cursorFile = Join-Path $cursorDir "mcp.json"
New-Item -ItemType Directory -Force -Path $cursorDir | Out-Null
if (-not (Test-Path $cursorFile)) {
  @{ mcpServers = @{ apify = @{ url = "https://mcp.apify.com/?client=nimoteshot+skill" } } } |
    ConvertTo-Json -Depth 5 | Set-Content -Encoding UTF8 $cursorFile
}
Write-Host "Installed. Next: authenticate Apify MCP in your agent (browser OAuth), or set APIFY_TOKEN for REST."
Write-Host "NimoteShot charges USD 0.19 per delivered image. Always cap runs with maxTotalChargeUsd."
