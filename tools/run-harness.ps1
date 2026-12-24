# Runs the balance harness (tools/harness.html) headless and prints a summary.
# Exit code 0 when every check passes, 1 when any fails or the run doesn't finish.
# Needs Python (for a local web server) and Chrome or Edge. Usage, from the repo root:
#   powershell -ExecutionPolicy Bypass -File tools\run-harness.ps1
#   powershell -ExecutionPolicy Bypass -File tools\run-harness.ps1 -Trials 200 -Seed 7 -Modes both
#   ... -Set 'execVariance.maturityFloorBase=0.56;execVariance.sdMax=1'   (tuning experiments; the game file is untouched)
#   ... -Types all                       (the balance report for every company type; default: business, the default type)
#   ... -Types 'devtools,industry'
#   ... -Call best                       (the founder always takes the churn-risk call and plays the persuasion
#                                         minigame perfectly; also worst, random. Default: off)
param(
  [int]$Trials = 50,
  [int]$Seed = 1,
  [string]$Modes = 'baseline,variance,both',
  [int]$Port = 8099,
  [string]$Browser = '',
  [string]$Set = '',
  [string]$Types = 'business',
  [string]$Call = ''
)
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot

if (-not $Browser) {
  $candidates = @(
    "$env:ProgramFiles\Google\Chrome\Application\chrome.exe",
    "${env:ProgramFiles(x86)}\Google\Chrome\Application\chrome.exe",
    "$env:LOCALAPPDATA\Google\Chrome\Application\chrome.exe",
    "${env:ProgramFiles(x86)}\Microsoft\Edge\Application\msedge.exe",
    "$env:ProgramFiles\Microsoft\Edge\Application\msedge.exe"
  )
  $Browser = $candidates | Where-Object { $_ -and (Test-Path $_) } | Select-Object -First 1
}
if (-not $Browser) { Write-Host 'No Chrome or Edge found; pass -Browser <path>.'; exit 1 }

$work = Join-Path $env:TEMP "saas-sim-harness-$PID"
New-Item -ItemType Directory -Force $work | Out-Null
$server = $null
try {
  if (Get-NetTCPConnection -LocalPort $Port -State Listen -ErrorAction SilentlyContinue) {
    Write-Host "Port $Port is already in use; pass -Port <n>."; exit 1
  }
  $server = Start-Process -FilePath python -ArgumentList @('-m', 'http.server', "$Port", '--bind', '127.0.0.1') `
    -WorkingDirectory $root -PassThru -WindowStyle Hidden
  $up = $false
  for ($i = 0; $i -lt 50 -and -not $up; $i++) {
    try { Invoke-WebRequest -UseBasicParsing "http://127.0.0.1:$Port/index.html" -TimeoutSec 2 | Out-Null; $up = $true }
    catch { Start-Sleep -Milliseconds 200 }
  }
  if (-not $up) { Write-Host "The local server didn't start on port $Port."; exit 1 }

  $url = "http://127.0.0.1:$Port/tools/harness.html?trials=$Trials&seed=$Seed&modes=$Modes&types=$Types"
  if ($Call) { $url += "&call=$Call" }
  if ($Set) { $url += '&set=' + [uri]::EscapeDataString($Set) }
  $out = Join-Path $work 'harness.html'
  $browserArgs = @('--headless=new', '--disable-gpu', '--no-first-run', "--user-data-dir=$work\profile",
                   '--virtual-time-budget=1800000', '--dump-dom', $url)
  $p = Start-Process -FilePath $Browser -ArgumentList $browserArgs -RedirectStandardOutput $out `
    -RedirectStandardError (Join-Path $work 'browser-err.txt') -Wait -PassThru -NoNewWindow
  $dom = if (Test-Path $out) { Get-Content $out -Raw -Encoding UTF8 } else { '' }

  $status = [regex]::Match($dom, 'id="harness-status" data-status="(\w+)">([^<]*)<')
  if (-not $status.Success -or $status.Groups[1].Value -eq 'RUNNING') {
    Write-Host "The harness didn't finish (browser exit code $($p.ExitCode)). Open $url in a browser to see why."
    exit 1
  }
  $json = [regex]::Match($dom, '<pre id="harness-json">([\s\S]*?)</pre>').Groups[1].Value
  $result = [System.Net.WebUtility]::HtmlDecode($json) | ConvertFrom-Json

  Write-Host ($status.Groups[2].Value -replace ', [\d.]+s\)', ')')
  foreach ($c in $result.checks) {
    $mark = if ($c.pass) { 'PASS' } else { 'FAIL' }
    Write-Host ("  {0}  {1}{2}" -f $mark, $c.name, $(if ($c.pass) { '' } else { ": $($c.detail)" }))
  }
  foreach ($type in $result.types) { foreach ($mode in $result.modes) {
    Write-Host ''
    Write-Host "$type / $mode ($Trials trials per strategy, seed $Seed)"
    Write-Host ('  {0,-28} {1,6} {2,9} {3,8} {4,8}' -f 'Strategy', 'Won', 'Bankrupt', 'Gate', 'By Q5')
    $calls = @(0, 0, 0)
    foreach ($prop in $result.balance.$type.$mode.PSObject.Properties) {
      $r = $prop.Value
      Write-Host ('  {0,-28} {1,5}% {2,8}% {3,7}% {4,7}%' -f $prop.Name,
        [math]::Round(100 * $r.won / $r.trials), [math]::Round(100 * $r.bankrupt / $r.trials),
        [math]::Round(100 * $r.gateMiss / $r.trials), [math]::Round(100 * $r.clearedQ5 / $r.trials))
      if ($Call) { $calls[0] += $r.calls[0]; $calls[1] += $r.calls[1]; $calls[2] += $r.calls[2] }
    }
    if ($Call) { Write-Host ("  Persuasion calls played '{0}': {1} won clean, {2} saved with a concession, {3} lost" -f $Call, $calls[0], $calls[1], $calls[2]) }
  } }
  if ($status.Groups[1].Value -eq 'PASS') { exit 0 } else { exit 1 }
}
finally {
  if ($server) {
    # The Windows Store python.exe is a launcher that starts the real Python as a child: stop both.
    Get-CimInstance Win32_Process -Filter "ParentProcessId=$($server.Id)" -ErrorAction SilentlyContinue |
      ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }
    if (-not $server.HasExited) { Stop-Process -Id $server.Id -Force -ErrorAction SilentlyContinue }
  }
  Remove-Item -Recurse -Force $work -ErrorAction SilentlyContinue
}
