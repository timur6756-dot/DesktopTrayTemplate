# ============================================
# DesktopTrayTemplate Developer Launcher
# Windows PowerShell 5.1 / Windows 10
# ============================================

# --------------------------------------------
# Project root
# --------------------------------------------

# Determine the project root automatically.
# This keeps the launcher portable if the repository
# is moved or cloned into another directory.

$Project = $PSScriptRoot

Set-Location $Project

Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host " DesktopTrayTemplate Developer Environment" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""

# --------------------------------------------
# Check Python
# --------------------------------------------

if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    Write-Host "ERROR: Python not found in PATH." -ForegroundColor Red
    Pause
    exit 1
}

# --------------------------------------------
# Check Git
# --------------------------------------------

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Write-Host "ERROR: Git not found in PATH." -ForegroundColor Red
    Pause
    exit 1
}

# --------------------------------------------
# Create virtual environment if necessary
# --------------------------------------------

$VenvActivate = Join-Path $Project ".venv\Scripts\Activate.ps1"

if (-not (Test-Path $VenvActivate)) {

    Write-Host "Creating Python virtual environment..." -ForegroundColor Yellow

    python -m venv .venv

    if ($LASTEXITCODE -ne 0) {
        Write-Host "ERROR: Failed to create .venv." -ForegroundColor Red
        Pause
        exit 1
    }

    Write-Host "Virtual environment created." -ForegroundColor Green
}

# --------------------------------------------
# Activate virtual environment
# --------------------------------------------

. $VenvActivate

Write-Host "Virtual environment activated." -ForegroundColor Green
Write-Host ""

# --------------------------------------------
# Environment information
# --------------------------------------------

$PythonVersion = python --version 2>&1
$GitVersion = git --version
$CurrentBranch = git branch --show-current

Write-Host "Environment" -ForegroundColor Cyan
Write-Host "-----------"
Write-Host "Project : $Project"
Write-Host "Python  : $PythonVersion"
Write-Host "Git     : $GitVersion"
Write-Host "Branch  : $CurrentBranch"
Write-Host "Venv    : $env:VIRTUAL_ENV"
Write-Host ""

# --------------------------------------------
# Git status
# --------------------------------------------

Write-Host "Git status" -ForegroundColor Cyan
Write-Host "----------"

git status --short

if ($LASTEXITCODE -eq 0) {

    $Changes = git status --porcelain

    if (-not $Changes) {
        Write-Host "Working tree clean." -ForegroundColor Green
    }
}

Write-Host ""

# --------------------------------------------
# Update remote information
# Safe: fetch only, no pull
# --------------------------------------------

Write-Host "Checking remote repository..." -ForegroundColor Cyan

git fetch --quiet

if ($LASTEXITCODE -eq 0) {
    Write-Host "Remote information updated." -ForegroundColor Green
}
else {
    Write-Host "WARNING: git fetch failed." -ForegroundColor Yellow
}

Write-Host ""

# ============================================
# Developer helper functions
# ============================================

# --------------------------------------------
# Git
# --------------------------------------------

function gs {
    git status @args
}

function gss {
    git status --short @args
}

function ga {
    git add @args
}

function gaa {
    git add --all
}

function gc {
    git commit @args
}

function gcm {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Message
    )

    git commit -m $Message
}

function gp {
    git push @args
}

function gpl {
    git pull @args
}

function gf {
    git fetch @args
}

function gb {
    git branch @args
}

function gco {
    git checkout @args
}

function gsw {
    git switch @args
}

function gl {
    git log --oneline --graph --decorate -20
}

function gla {
    git log --oneline --graph --decorate --all -30
}

function gd {
    git diff @args
}

function gds {
    git diff --staged @args
}

# --------------------------------------------
# Python
# --------------------------------------------

function py {
    python @args
}

function pipi {
    python -m pip install @args
}

function pipu {
    python -m pip install --upgrade @args
}

function piplist {
    python -m pip list
}

function pipout {
    python -m pip list --outdated
}

# --------------------------------------------
# Tests
# --------------------------------------------

function test {
    python -m pytest @args
}

function testv {
    python -m pytest -v @args
}

function testq {
    python -m pytest -q @args
}

function testfail {
    python -m pytest -x -v @args
}

# --------------------------------------------
# Project
# --------------------------------------------

function root {
    Set-Location $Project
}

function venv {
    Write-Host $env:VIRTUAL_ENV
}

function clsdev {
    Clear-Host
    Set-Location $Project
}

function treep {
    tree /F
}

# --------------------------------------------
# VS Code
# --------------------------------------------

function codehere {
    code .
}

function codereload {
    code --reuse-window .
}

# --------------------------------------------
# Safe aliases
# --------------------------------------------

Set-Alias ll Get-ChildItem

# NOTE:
#
# Do NOT redefine "cls".
#
# Windows PowerShell already provides:
#
# cls -> Clear-Host
#
# with the AllScope option.

# --------------------------------------------
# Help
# --------------------------------------------

function devhelp {

    Write-Host ""
    Write-Host "DesktopTrayTemplate developer commands" -ForegroundColor Cyan
    Write-Host "-------------------------------------"

    Write-Host ""
    Write-Host "Git:"
    Write-Host "  gs         git status"
    Write-Host "  gss        git status --short"
    Write-Host "  ga FILE    git add FILE"
    Write-Host "  gaa        git add --all"
    Write-Host "  gc         git commit"
    Write-Host "  gcm TEXT   git commit -m TEXT"
    Write-Host "  gp         git push"
    Write-Host "  gpl        git pull"
    Write-Host "  gf         git fetch"
    Write-Host "  gb         git branch"
    Write-Host "  gco        git checkout"
    Write-Host "  gsw        git switch"
    Write-Host "  gl         short git log"
    Write-Host "  gla        git log --all"
    Write-Host "  gd         git diff"
    Write-Host "  gds        git diff --staged"

    Write-Host ""
    Write-Host "Python:"
    Write-Host "  py         python"
    Write-Host "  pipi       python -m pip install"
    Write-Host "  pipu       python -m pip install --upgrade"
    Write-Host "  piplist    installed packages"
    Write-Host "  pipout     outdated packages"

    Write-Host ""
    Write-Host "Tests:"
    Write-Host "  test       pytest"
    Write-Host "  testv      pytest -v"
    Write-Host "  testq      pytest -q"
    Write-Host "  testfail   pytest -x -v"

    Write-Host ""
    Write-Host "Project:"
    Write-Host "  root       go to project root"
    Write-Host "  venv       show active virtual environment"
    Write-Host "  treep      show project tree"
    Write-Host "  ll         list directory"
    Write-Host "  cls        clear screen (built-in PowerShell alias)"
    Write-Host "  clsdev     clear screen and return to project root"
    Write-Host "  codehere   open project in VS Code"
    Write-Host "  codereload reuse current VS Code window"
    Write-Host "  devhelp    show this help"
    Write-Host ""
}

# --------------------------------------------
# VS Code
# --------------------------------------------

if (Get-Command code -ErrorAction SilentlyContinue) {

    Write-Host "VS Code detected." -ForegroundColor Green
    Write-Host "Opening project in VS Code..." -ForegroundColor Cyan

    code --reuse-window .
}
else {
    Write-Host "VS Code command 'code' not found in PATH." -ForegroundColor Yellow
}

# --------------------------------------------
# Ready
# --------------------------------------------

Write-Host ""
Write-Host "Developer environment ready." -ForegroundColor Green
Write-Host "Type devhelp for available commands." -ForegroundColor DarkGray
Write-Host ""