$env:PYTHONPATH = "c:\AI-Nexpay\Nexpay_DB_AI"
$env:PYTHONIOENCODING = "utf-8"
$env:MONGO_URI = "mongodb://admin:$($env:MONGO_PASSWORD)@127.0.0.1:28017/?authSource=admin"

Write-Host "STEP 0: CLEANUP"
docker stop nexpay-pg-milano-stg 2>$null
docker rm nexpay-pg-milano-stg 2>$null
docker start nexpay-pg-bratislava-dev
docker start nexpay-pg-milano-dev
# Clean MongoDB
docker exec nexpay-mongodb mongosh nexpay_cmdb --username admin --password $env:MONGO_PASSWORD --authenticationDatabase admin --eval "db.monitoring_alerts.deleteMany({}); db.inventory_databases.deleteMany({});"

Write-Host "Environment Clean. Waiting for DBs..."
Start-Sleep -Seconds 10

Write-Host "STEP 1: DEPLOYING NEW DATABASE (Milano STG)..."
docker run -d --name nexpay-pg-milano-stg -p 5435:5432 -e POSTGRES_PASSWORD=$env:DB_ADMIN_PASSWORD postgres:15
Start-Sleep -Seconds 10

Write-Host "STEP 2: RUNNING SCOUT (Discovery phase - Everything UP)..."
python c:\AI-Nexpay\Nexpay_DB_AI\Agents\Scout\main.py

Write-Host "STEP 3: DISASTER - BRATISLAVA DOWN..."
docker stop nexpay-pg-bratislava-dev
Start-Sleep -Seconds 5

Write-Host "STEP 4: RUNNING CRITICAL ALERT AGENT (Detection)..."
python c:\AI-Nexpay\Nexpay_DB_AI\Agents\CriticalAlert\main.py --email mohamed.d.n.2002@gmail.com --once

Write-Host "STEP 5: RUNNING AI ORCHESTRATOR (Response)..."
python c:\AI-Nexpay\Nexpay_DB_AI\Orchestrator\main.py --once
