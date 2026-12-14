[CmdletBinding()]
param([ValidateNotNullOrEmpty()][string] $Message = 'Update website')

$ErrorActionPreference = 'Stop'

function Invoke-Checked([scriptblock] $Command) {
    & $Command
    if ($LASTEXITCODE -ne 0) {
        throw "Command failed with exit code ${LASTEXITCODE}: $Command"
    }
}

Push-Location -LiteralPath $PSScriptRoot
try {
    if (-not (Test-Path -LiteralPath '.git')) {
        throw 'Run this script from the website Git checkout.'
    }
    $branch = git branch --show-current
    if ($LASTEXITCODE -ne 0 -or $branch -ne 'main') {
        throw 'Switch to the website main branch before publishing.'
    }

    Invoke-Checked { py -3 build.py }
    Invoke-Checked {
        git add -A -- .gitignore README.md build.py content.json templates docs Publish-Website.ps1 'Publish Website.cmd'
    }
    git diff --cached --quiet
    switch ($LASTEXITCODE) {
        0 { Write-Host 'No new changes to commit.' }
        1 { Invoke-Checked { git commit -m $Message } }
        default { throw 'Could not check the staged changes.' }
    }
    Invoke-Checked { git push --set-upstream origin main }
    Write-Host 'Pushed main. Check the Pages deployment at https://mikey-fernandez2.github.io/'
}
finally {
    Pop-Location
}
