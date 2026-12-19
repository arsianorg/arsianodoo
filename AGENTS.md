# Odoo 20.0 Two-Environment Operations Guide (`AGENTS.md`)

This repository runs **Odoo 20.0 Community Edition** with **PostgreSQL 16** across two environments using Docker Compose overlays:

1. **Laptop Development** (`docker-compose.yml` + `docker-compose.dev.yml`) — single-worker dev server with auto-reload, debug logging, bound strictly to `127.0.0.1:8069`.
2. **Office Xeon LAN Production** (`docker-compose.yml` + `docker-compose.prod.yml`) — multi-worker prefork server behind an **Nginx** reverse proxy on port `80` (routing HTTP to `odoo:8069` and `/websocket` to `odoo:8072`), with read-only config and restart policies.

---

## 1. Repository Layout

| Path | Purpose | Tracked in GitHub? |
| --- | --- | --- |
| `docker-compose.yml` | Base stack: `db` (`postgres:16`), `odoo` (`odoo:20.0`), named volumes (`odoo-db-data`, `odoo-web-data`), isolated `odoo-backend` network (`internal: true`), `odoo-frontend` network | Yes |
| `docker-compose.dev.yml` | Laptop overlay: binds `127.0.0.1:8069:8069`, mounts `config/odoo.dev.conf`, runs `odoo --dev=reload` | Yes |
| `docker-compose.prod.yml` | Xeon LAN overlay: adds `nginx` on port `80:80`, mounts `config/odoo.prod.conf:ro`, enforces `.env` secrets, sets `restart: unless-stopped` on all services | Yes |
| `.env.example` | Safe template listing required environment variables (`POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `ODOO_ADMIN_PASSWD`) | Yes |
| `.env` | **Local secrets** copied from `.env.example` (never share or commit) | **No** (gitignored) |
| `config/odoo.dev.conf` | Laptop Odoo config (`workers = 0`, `list_db = True`, `log_level = debug`) | Yes |
| `config/odoo.prod.conf` | Xeon Odoo config (`workers = 5`, `max_cron_threads = 2`, `proxy_mode = True`, `log_level = warn`, `list_db = True` until initial DB creation) | Yes |
| `nginx/default.conf` | Reverse proxy config forwarding `X-Forwarded-*` headers and WebSocket `Upgrade` headers on `/websocket` | Yes |
| `addons/office_custom_suite/` | Our custom Odoo 20.0 module skeleton with `Office Staff` / `Office Manager` roles | Yes |
| `backups/` | Local database & filestore backup folder (created when backing up) | **No** (gitignored) |
| `odoo/` | Upstream Odoo 20.0 source snapshot (reference only — **do not edit**) | **No** (local-only, gitignored) |
| `documentation/` | Upstream Odoo 20.0 official docs snapshot (reference only — **do not edit**) | **No** (local-only, gitignored) |

### Where business data lives (and critical safety rule)

- **`odoo-db-data`**: PostgreSQL 16 database volume (records, users, invoices, settings).
- **`odoo-web-data`**: Odoo filestore volume (attachments, images, PDFs, sessions).
- **Network isolation**: PostgreSQL is attached **only** to the internal `odoo-backend` network (`internal: true`) and publishes no host ports.

> **CRITICAL:** Never run `docker compose down -v`. Adding `-v` permanently deletes both Docker volumes and wipes all business data and attachments.

---

## 2. Keeping Credentials Out of Git

1. Copy `.env.example` to `.env` on **each** machine (laptop and Xeon host):
   ```powershell
   Copy-Item .env.example .env
   ```
   *(Linux/macOS: `cp .env.example .env`)*
2. Edit `.env` locally with strong, unique values for `POSTGRES_PASSWORD` and `ODOO_ADMIN_PASSWD` (use a password manager).
3. Odoo 20.0 reads **`ODOO_ADMIN_PASSWD`** natively from the container environment with higher precedence than `odoo.conf` — this lets `config/odoo.prod.conf` stay mounted read-only (`:ro`) with zero secrets inside it.
4. `docker-compose.prod.yml` intentionally **refuses to start** if `POSTGRES_PASSWORD` or `ODOO_ADMIN_PASSWD` is missing from `.env`.
5. Remember: `.env` is excluded in `.gitignore`. Before every commit, run `git status` and `git diff --staged` to confirm no passwords, `.env` files, or backup dumps are staged.
6. **Important**: `POSTGRES_USER` and `POSTGRES_PASSWORD` take effect only when `odoo-db-data` is initialized for the first time. Changing the password later requires updating it inside PostgreSQL as well as `.env`.

---

## 3. Daily Commands by Environment

### A. Laptop Development (`docker-compose.dev.yml`)

```powershell
# Start (first run downloads images)
docker compose -f docker-compose.yml -f docker-compose.dev.yml up -d

# Check status and health
docker compose -f docker-compose.yml -f docker-compose.dev.yml ps

# Follow logs (Ctrl+C exits log view without stopping Odoo)
docker compose -f docker-compose.yml -f docker-compose.dev.yml logs -f odoo

# Restart Odoo (e.g., after editing config/odoo.dev.conf or adding a new module)
docker compose -f docker-compose.yml -f docker-compose.dev.yml restart odoo

# Stop safely (keeps all data)
docker compose -f docker-compose.yml -f docker-compose.dev.yml stop
# or remove containers while keeping volumes (NEVER add -v):
docker compose -f docker-compose.yml -f docker-compose.dev.yml down
```

Open **`http://localhost:8069`**.

### B. Office Xeon LAN Production (`docker-compose.prod.yml`)

Run on the Xeon workstation (after configuring `.env`):

```powershell
# Start / apply compose changes
docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d

# Check status and health (db, odoo, nginx should all be healthy)
docker compose -f docker-compose.yml -f docker-compose.prod.yml ps

# Follow logs
docker compose -f docker-compose.yml -f docker-compose.prod.yml logs -f odoo nginx

# Restart after config or module updates
docker compose -f docker-compose.yml -f docker-compose.prod.yml restart odoo

# Stop safely (NEVER add -v)
docker compose -f docker-compose.yml -f docker-compose.prod.yml down
```

Open **`http://<xeon-lan-ip>/`** from any machine on the office LAN.

#### Post-install hardening on the Xeon host (do once)
After creating your initial production database via `http://<xeon-lan-ip>/web/database/manager`:
1. Edit `config/odoo.prod.conf` and change `list_db = True` to **`list_db = False`**.
2. Optionally uncomment and set `dbfilter = ^<your_db_name>$` to match your exact database name.
3. Restart Odoo:
   ```powershell
   docker compose -f docker-compose.yml -f docker-compose.prod.yml restart odoo
   ```

---

## 4. Workflow: Laptop -> GitHub -> Xeon LAN

1. **Develop & test on your laptop**
   - Make changes inside `./addons/office_custom_suite/` (never edit `./odoo/`).
   - Python changes auto-reload under `--dev=reload`. For XML/manifest/security changes, upgrade the module (Section 5) and verify in `http://localhost:8069`.
   - Bump `version` in `addons/office_custom_suite/__manifest__.py` when shipping meaningful updates (e.g., `20.0.1.0.1`).
2. **Verify and push to GitHub**
   ```powershell
   git status
   git diff --staged   # double-check no secrets, .env, or dumps
   git add addons/office_custom_suite config/ nginx/ docker-compose*.yml .gitignore .env.example AGENTS.md
   git commit -m "Describe your change"
   git push origin main
   ```
   *(Note: this repo uses Git's SHA-256 object format, `extensions.objectformat=sha256`.)*
3. **Back up the Xeon database FIRST** (Section 6). Never deploy module changes onto production without a fresh backup.
4. **Pull & deploy on the Xeon workstation**
   ```powershell
   git pull origin main
   docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d
   docker compose -f docker-compose.yml -f docker-compose.prod.yml run --rm odoo -- -d <prod_db_name> -u office_custom_suite --stop-after-init --no-http
   docker compose -f docker-compose.yml -f docker-compose.prod.yml restart odoo
   ```
5. **Check logs and smoke-test** in a browser on the LAN (`logs -f odoo nginx`). If anything breaks, roll back using your backup from Step 3.

---

## 5. Installing & Upgrading `office_custom_suite`

### First-time install (Dev or Prod)
1. Enable Developer Mode: **Settings** -> scroll down -> **Activate the developer mode**.
2. Go to **Apps** -> **Update Apps List** -> **Update**.
3. Search for **Office Custom Suite** and click **Activate**.

Or via CLI:
```powershell
# Laptop Dev
docker compose -f docker-compose.yml -f docker-compose.dev.yml run --rm odoo -- -d <dev_db_name> -i office_custom_suite --stop-after-init --no-http
docker compose -f docker-compose.yml -f docker-compose.dev.yml restart odoo

# Xeon Prod
docker compose -f docker-compose.yml -f docker-compose.prod.yml run --rm odoo -- -d <prod_db_name> -i office_custom_suite --stop-after-init --no-http
docker compose -f docker-compose.yml -f docker-compose.prod.yml restart odoo
```

### Upgrading after code changes (`-u office_custom_suite`)
```powershell
# Laptop Dev
docker compose -f docker-compose.yml -f docker-compose.dev.yml run --rm odoo -- -d <dev_db_name> -u office_custom_suite --stop-after-init --no-http
docker compose -f docker-compose.yml -f docker-compose.dev.yml restart odoo

# Xeon Prod (back up first!)
docker compose -f docker-compose.yml -f docker-compose.prod.yml run --rm odoo -- -d <prod_db_name> -u office_custom_suite --stop-after-init --no-http
docker compose -f docker-compose.yml -f docker-compose.prod.yml restart odoo
```

### Important Odoo 20.0 module conventions
When adding custom models to `addons/office_custom_suite/`:
- **Access control (`security/ir.access.csv`)**: Odoo 20.0 **removed `ir.model.access`** and unified model permissions + record rules into **`ir.access`**. Use `security/ir.access.csv` with header:
  ```csv
  id,name,model_id,group_id/id,operation,domain
  access_my_model_staff,my.model.staff,my.model,office_custom_suite.group_office_staff,ru,
  access_my_model_manager,my.model.manager,my.model,office_custom_suite.group_office_manager,crud,
  ```
  (`operation` is a subset of `crud`: `c`=create, `r`=read, `u`=update, `d`=delete.)
- **Security groups (`security/office_security.xml`)**: Odoo 20.0 groups belong to a `res.groups.privilege` record (`privilege_id`) and assign users via `user_ids` (not legacy `category_id` / `users`).
- **Roles included**:
  - `office_custom_suite.group_office_staff` (**Office Staff**) — implies `base.group_user`.
  - `office_custom_suite.group_office_manager` (**Office Manager**) — implies `group_office_staff`, assigned to `base.user_root` and `base.user_admin`.

---

## 6. Backing Up & Restoring

Always keep backup copies inside `./backups/` (gitignored) **and** copy critical backups off-machine.

### Method A (Easiest — when `list_db = True`)
1. Open `/web/database/manager` (`http://localhost:8069/web/database/manager` on dev, or `http://<xeon-lan-ip>/web/database/manager` on prod before disabling `list_db`).
2. Click **Backup** -> enter your Master Password (`ODOO_ADMIN_PASSWD`) -> choose **`zip (includes filestore)`**.
3. Save into `./backups/` with the date in the filename.

### Method B (Command Line — works even with `list_db = False`)
```powershell
New-Item -ItemType Directory -Force backups

# Database dump (written inside container first so PowerShell never corrupts binary output)
docker compose -f docker-compose.yml -f docker-compose.prod.yml exec db sh -c 'pg_dump -U "$POSTGRES_USER" -Fc "<your_db_name>" -f /tmp/odoo_db.dump'
docker compose -f docker-compose.yml -f docker-compose.prod.yml cp db:/tmp/odoo_db.dump ./backups/odoo_db.dump
docker compose -f docker-compose.yml -f docker-compose.prod.yml exec db rm -f /tmp/odoo_db.dump

# Filestore snapshot
docker compose -f docker-compose.yml -f docker-compose.prod.yml run --rm --no-deps --entrypoint tar -v "${PWD}/backups:/backups" odoo -czf /backups/odoo_filestore.tar.gz -C /var/lib/odoo .
```
*(Swap `docker-compose.prod.yml` for `docker-compose.dev.yml` when backing up your laptop.)*

To list database names inside PostgreSQL:
```powershell
docker compose -f docker-compose.yml -f docker-compose.prod.yml exec db sh -c 'psql -U "$POSTGRES_USER" -l'
```

**Restore tip:** Always test restoring a backup into a **new database name** first rather than overwriting your live database.

---

## 7. Quick Troubleshooting

| Issue | What to check |
| --- | --- |
| `docker-compose.prod.yml` refuses to start with `Set POSTGRES_PASSWORD in .env` | Copy `.env.example` to `.env` on the Xeon host and set strong values for `POSTGRES_PASSWORD` and `ODOO_ADMIN_PASSWD`. |
| Cannot reach `localhost:8069` (dev) or `nginx` returns `502` (prod) | Verify `http_interface = 0.0.0.0` remains set in `config/odoo.dev.conf` and `config/odoo.prod.conf` (Odoo 20.0 defaults to `127.0.0.1`), and wait ~30s for `db` and `odoo` healthchecks. |
| Real-time chat/notifications disconnect behind Nginx | Confirm `nginx/default.conf` routes `/websocket` to `http://odoochat` (`odoo:8072`) with `Upgrade` and `Connection` headers and `workers > 0` in `config/odoo.prod.conf`. |
| `office_custom_suite` install fails with `ir.model.access` error | Make sure you are using Odoo 20.0's `security/ir.access.csv` (not legacy `ir.model.access.csv`). |
| Port `80` busy on Xeon host | Stop the conflicting web service (e.g., IIS/Apache) or change `"80:80"` in `docker-compose.prod.yml`. |

---

## 8. Notes for AI Coding Agents

- **Never edit `odoo/` or `documentation/`** — put all custom code in `addons/` (primarily `addons/office_custom_suite/`).
- **Never run destructive Docker/DB commands** (`down -v`, `volume rm`, dropping DBs) without explicit user confirmation.
- **Do not start containers** unless explicitly asked.
- **Preserve Odoo 20.0 invariants**:
  - `http_interface = 0.0.0.0` in both `config/odoo.dev.conf` and `config/odoo.prod.conf`.
  - `postgres:16` pinned with `/var/lib/postgresql/data` (`MIN_PG_VERSION = 16`).
  - `odoo-backend` remains `internal: true` with no host ports on `db`.
  - `ir.access` (`security/ir.access.csv`), `res.groups.privilege`, and `user_ids` in custom addons.
- **Never commit `.env`, plaintext passwords, logs, or backup dumps.** Always check `git status` after edits.

---

## Relay Protocol
1. Follow the handoff rules in `RELAY_LOG.md` and execute ONLY the Task ID specified in the prompt.
2. Append the completed task entry (under 12 lines) under `## Log` in `RELAY_LOG.md` using its exact template.
3. Return ONLY the newly appended task block inside a single Markdown code fence in chat—no extra narration.
