Write-Host "Creating test file..."
"Hello, this is a test file." | Out-File mytext.txt

Write-Host "Starting server..."
$server = Start-Process -FilePath "python" -ArgumentList "server.py" -NoNewWindow -PassThru
Start-Sleep -Seconds 1

Write-Host "Generating 100MB file..."
python generate100mb.py

Write-Host "Measuring latency..."
python ping_server.py > latency.txt

Write-Host "Transferring file and measuring bandwidth..."
python propysk.py

Write-Host "Plotting bandwidth graph..."
python graph.py

Write-Host "Stopping server..."
Stop-Process -Id $server.Id




