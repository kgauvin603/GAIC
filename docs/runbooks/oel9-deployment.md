# OEL9 Deployment Runbook

## Target path

```bash
/mnt/apps/end-state-architecture
```

## Install scaffold

```bash
sudo mkdir -p /mnt/apps/end-state-architecture
sudo chown -R $USER:$USER /mnt/apps/end-state-architecture
git clone <repo-url> /mnt/apps/end-state-architecture
cd /mnt/apps/end-state-architecture
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python -m app.main --check-config
```

## Runtime directories

```bash
mkdir -p var/audit var/object-store var/tmp logs
chmod 750 var logs
```

## systemd

Copy `deploy/systemd/end-state-architecture.service` to `/etc/systemd/system/`, then:

```bash
sudo systemctl daemon-reload
sudo systemctl enable end-state-architecture
sudo systemctl start end-state-architecture
sudo systemctl status end-state-architecture
```

## Production hardening checklist

- Run as a dedicated non-root service user.
- Store secrets in approved secret management, not `.env`.
- Restrict filesystem permissions under `/mnt/apps`.
- Enable TLS at the reverse proxy or approved ingress layer.
- Enable audit-log retention and rotation.
- Confirm MCP servers are read-only unless explicitly approved.
- Run evaluation suite before promotion.
