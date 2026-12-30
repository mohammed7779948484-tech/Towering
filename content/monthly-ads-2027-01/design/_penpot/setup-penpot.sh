#!/usr/bin/env bash
# Self-host Penpot locally (localhost only) from the official compose file, plus a local account.
# Idempotent. Nothing here is exposed beyond 127.0.0.1; no hosted service is used.
set -euo pipefail
DIR="${PENPOT_DIR:-/home/user/thirdparty/penpot}"
mkdir -p "$DIR" && cd "$DIR"
if [ ! -f docker-compose.yaml ]; then
  curl -fsSL -o docker-compose.yaml https://raw.githubusercontent.com/penpot/penpot/main/docker/images/docker-compose.yaml
  KEY="$(python3 -c 'import secrets; print(secrets.token_urlsafe(64))')"
  sed -i \
    -e "s|PENPOT_SECRET_KEY: change-this-insecure-key|PENPOT_SECRET_KEY: $KEY|" \
    -e 's|PENPOT_TELEMETRY_ENABLED: "true"|PENPOT_TELEMETRY_ENABLED: "false"|' \
    -e 's|enable-mcp$|enable-mcp enable-registration enable-login-with-password enable-access-tokens disable-telemetry|' \
    -e 's|- 9001:8080|- 127.0.0.1:9001:8080|' \
    -e 's|      # PENPOT_DISABLE_IPV6_LISTEN: "true"|      PENPOT_DISABLE_IPV6_LISTEN: "true"|' \
    docker-compose.yaml
fi
sudo docker compose -p penpot -f docker-compose.yaml up -d
for i in $(seq 1 60); do
  code="$(curl -s --noproxy localhost,127.0.0.1 -o /dev/null -w '%{http_code}' http://localhost:9001/ || true)"
  [ "$code" = 200 ] && break; sleep 3
done
echo "frontend: HTTP $code"
if [ ! -f local-account.txt ]; then
  sleep 10
  PW="$(python3 -c 'import secrets; print(secrets.token_urlsafe(18))')"
  ( umask 077; printf 'email=designer@towering.local\npassword=%s\n' "$PW" > local-account.txt )
  sudo docker exec penpot-penpot-backend-1 python3 manage.py create-profile \
    -n "Towering Design (local)" -e designer@towering.local -p "$PW" --skip-tutorial --skip-walkthrough
fi
echo "Penpot at http://localhost:9001 (account in $DIR/local-account.txt, outside Git)"
