param(
    [int]$Item = 10,
    [ValidateRange(1, 12)][int]$StartMonth = 7,
    [ValidateRange(1, 12)][int]$Periods = 3,
    [string]$BaseUrl = "http://127.0.0.1:8000"
)

$healthUrl = "$BaseUrl/health"
$forecastUrl = "$BaseUrl/forecast"

Write-Host "Checking API health at $healthUrl ..."
$health = Invoke-RestMethod -Method Get -Uri $healthUrl
$health | ConvertTo-Json -Depth 4

$payload = @{
    item = $Item
    start_month = $StartMonth
    periods = $Periods
} | ConvertTo-Json -Compress

Write-Host "Sending forecast request to $forecastUrl ..."
$forecast = Invoke-RestMethod -Method Post -Uri $forecastUrl -ContentType "application/json" -Body $payload
$forecast | ConvertTo-Json -Depth 6

