$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$mvnHome = Get-ChildItem "$root\tools" -Directory -ErrorAction SilentlyContinue | Where-Object { $_.Name -like "apache-maven-*" } | Select-Object -First 1
if ($mvnHome) { $env:Path = "$($mvnHome.FullName)\bin;" + $env:Path }
Set-Location $root
mvn test
