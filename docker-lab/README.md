# 🐳 Docker Lab - Ambiente di Test

Questa directory contiene la configurazione Docker per l'ambiente di sviluppo e test.

## 🚀 Avvio

### V1 (Sistema Originale)
```powershell
cd docker-lab
docker-compose up -d
```

### V2 (Shadow Mode - Parallelo)
```powershell
cd docker-lab
docker-compose -f docker-compose-v2.yml up -d
```

> **Note**: V2 usa porte +1000 (es. 27017→28017), network separata (172.21.x.x), e volumi indipendenti.

## 📦 Servizi Inclusi

### Infrastruttura

| Servizio | Container | Porta | Descrizione |
|----------|-----------|-------|-------------|
| MongoDB | `nexpay-mongodb` | 27017 | Database CMDB |
| Mongo Express | `nexpay-mongo-express` | 8081 | UI MongoDB |
| Redis | `nexpay-redis` | 6379 | Message queue |
| Qdrant | `nexpay-qdrant` | 6333 | Vector DB per RAG |
| Ollama | `nexpay-ollama` | 11434 | LLM locale |

### Database di Test

| Database | Container | Tipo | Gateway |
|----------|-----------|------|---------|
| NEXPAY-PG-MILANO-PROD | `nexpay-pg-milano-prod` | PostgreSQL | gw-milano |
| NEXPAY-PG-MILANO-STG | `nexpay-pg-milano-stg` | PostgreSQL | gw-milano |
| NEXPAY-PG-MILANO-DEV | `nexpay-pg-milano-dev` | PostgreSQL | gw-milano |
| NEXPAY-PG-BRATISLAVA-PROD | `nexpay-pg-bratislava-prod` | PostgreSQL | gw-bratislava |
| NEXPAY-PG-BRATISLAVA-DEV | `nexpay-pg-bratislava-dev` | PostgreSQL | gw-bratislava |
| NEXPAY-ORACLE-CAIRO-PRIMARY | `nexpay-oracle-cairo-primary` | Oracle XE | gw-cairo |
| NEXPAY-ORACLE-CAIRO-REPLICA | `nexpay-oracle-cairo-replica` | Oracle XE | gw-cairo |

### Gateway

| Gateway | Container | Datacenter |
|---------|-----------|------------|
| gw-milano | `nexpay-gw-milano` | Milano, Italy |
| gw-bratislava | `nexpay-gw-bratislava` | Bratislava, Slovakia |
| gw-cairo | `nexpay-gw-cairo` | Cairo, Egypt |

---

## 🏷️ Labels Docker

I container database devono avere queste labels per essere rilevati da Scout:

```yaml
labels:
  - "db.type=POSTGRES"           # o ORACLE, MYSQL, etc.
  - "db.name=nexpay-pg-milano-prod"
  - "db.env=PROD"                # o DEV, STG
  - "db.gateway=gw-milano"
```

---

## 🔧 Comandi Utili

### Verifica status

```powershell
docker ps --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"
```

### Verifica logs

```powershell
docker logs nexpay-mongodb
docker logs nexpay-ollama
```

### Stop/Start gateway (per test alert)

```powershell
docker stop nexpay-gw-cairo    # Trigger DB_DOWN
docker start nexpay-gw-cairo   # Trigger DB_RECOVERY
```

### Accesso MongoDB

```powershell
docker exec -it nexpay-mongodb mongosh nexpay_cmdb
```

### Pull modelli Ollama

```powershell
docker exec nexpay-ollama ollama pull llama3:8b
docker exec nexpay-ollama ollama pull qwen2.5:14b
```

---

## 🔄 Reset Ambiente

```powershell
docker-compose down -v    # Stop e rimuovi volumi
docker-compose up -d      # Riavvia fresh
```

---

## 📝 Aggiungere un Nuovo Database

1. Aggiungi al `docker-compose.yaml`:
   ```yaml
   nexpay-pg-newdb:
     image: postgres:15
     container_name: nexpay-pg-newdb
     labels:
       - "db.type=POSTGRES"
       - "db.name=nexpay-pg-newdb"
       - "db.env=PROD"
       - "db.gateway=gw-milano"
     environment:
       POSTGRES_USER: postgres
       POSTGRES_PASSWORD: postgres
     networks:
       - nexpay-data-network
   ```

2. Riavvia:
   ```powershell
   docker-compose up -d
   ```

3. Scout lo rileverà automaticamente al prossimo ciclo.
