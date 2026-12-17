# Windows deployment helper
Write-Host "Starting Windows Security Monitor..."
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
