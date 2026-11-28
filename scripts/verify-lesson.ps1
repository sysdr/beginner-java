param(
  [Parameter(Mandatory = $true)]
  [ValidatePattern('^\d{2}$')]
  [string]$Lesson
)
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$mvnHome = Get-ChildItem "$root\tools" -Directory -ErrorAction SilentlyContinue | Where-Object { $_.Name -like "apache-maven-*" } | Select-Object -First 1
if ($mvnHome) { $env:Path = "$($mvnHome.FullName)\bin;" + $env:Path }
Set-Location $root
Write-Host "Verifying quizdeck-L$Lesson ..."
mvn -pl "quizdeck-L$Lesson" test
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
Write-Host "OK — L$Lesson tests green"
