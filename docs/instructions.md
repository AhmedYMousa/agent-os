```
cd infrastructure
docker compose down -v      # -v removes the named volume
docker compose up -d
docker exec -it infrastructure-db-1 psql -U postgres -d agent_os
```