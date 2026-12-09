# Publica los cambios locales del design language en GitHub.
# Uso (lo corre el agente, no Alejandro):
#   powershell -ExecutionPolicy Bypass -File scripts\sync_repo.ps1 -Message "v1.4: ..."
param([string]$Message = "Actualiza design language")

$ErrorActionPreference = "Stop"
$repo = Split-Path -Parent $PSScriptRoot
$skillSrc = "C:\Users\aleja\OneDrive\Agent_OS\skills\af-design-language\SKILL.md"

# La skill se edita solo en Agent_OS\skills; aquí se publica una copia.
if (Test-Path $skillSrc) {
    New-Item -ItemType Directory -Force (Join-Path $repo "skill") | Out-Null
    Copy-Item $skillSrc (Join-Path $repo "skill\SKILL.md") -Force
}

Set-Location $repo
git pull --rebase --autostash --quiet
git add -A
$pending = git status --porcelain
if ($pending) {
    git commit --quiet -m $Message
    git push --quiet
    Write-Output "Publicado: $Message"
} else {
    Write-Output "Sin cambios."
}
