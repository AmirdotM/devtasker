param(
    [switch]$RunCelery
)

Write-Host "Starting DevTasker development environment..."

# Activate virtual environment if present
if (Test-Path "$PSScriptRoot\Activate.ps1") {
    Write-Host "Activating virtual environment..."
    & "$PSScriptRoot\Activate.ps1"
} elseif (Test-Path "$PSScriptRoot\..\Scripts\Activate.ps1") {
    Write-Host "Activating project virtual environment..."
    & "$PSScriptRoot\..\Scripts\Activate.ps1"
} else {
    Write-Host "No activation script found; assuming environment is already active."
}

# Install Python dependencies
Write-Host "Installing dev requirements (no-op if already present)"
$req = Join-Path $PSScriptRoot "..\requirements.txt"
if (Test-Path $req) {
    pip install -r $req
}
pip install uvicorn --quiet

# Migrations
Write-Host "Applying migrations..."
& python (Join-Path $PSScriptRoot "..\manage.py") wait_for_db
& python (Join-Path $PSScriptRoot "..\manage.py") migrate

# Optional celery worker
if ($RunCelery) {
    Write-Host "Starting Celery worker in a new window..."
    Start-Process powershell -ArgumentList '-NoExit','-Command','celery -A devtasker worker -l info'
}

# Start server
Write-Host "Starting ASGI server (uvicorn) on 0.0.0.0:8000"
uvicorn devtasker.asgi:application --host 0.0.0.0 --port 8000 --reload
