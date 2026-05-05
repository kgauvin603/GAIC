# OEL9 Deployment Runbook

## Target path

```bash
/mnt/apps/GAIC
```

## Install baseline

```bash
sudo mkdir -p /mnt/apps/GAIC
sudo chown -R $USER:$USER /mnt/apps/GAIC
git clone <repo-url> /mnt/apps/GAIC
cd /mnt/apps/GAIC
make install
.venv/bin/python -m app.main --check-config
```

The installer or deployment-managed environment file must set `APP_HOME=/mnt/apps/GAIC`. The repository's `.env.example` uses a local development default instead.

## Runtime directories

```bash
mkdir -p var/audit var/object-store var/tmp logs
chmod 750 var logs
```

## systemd

Copy `deploy/systemd/gaic.service` to `/etc/systemd/system/`, then:

```bash
sudo systemctl daemon-reload
sudo systemctl enable gaic
sudo systemctl start gaic
sudo systemctl status gaic
```

## Production hardening checklist

- Run as a dedicated non-root service user.
- Store secrets in approved secret management or a root-managed environment file, not the checked-out `.env`.
- Restrict filesystem permissions under `/mnt/apps`.
- Enable TLS at the reverse proxy or approved ingress layer.
- Enable audit-log retention and rotation.
- Confirm MCP servers are read-only unless explicitly approved.
- Run evaluation suite before promotion.
