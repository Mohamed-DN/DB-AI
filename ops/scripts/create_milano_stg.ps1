docker run -d --name nexpay-pg-milano-stg -p 5435:5432 -e POSTGRES_PASSWORD=$env:DB_ADMIN_PASSWORD postgres:13
Write-Host "Milano STG Created."
