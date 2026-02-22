#!/usr/bin/env bash
set -euo pipefail

# Usage:
#   DB_NAME=odoo19_mig_final DB_USER=odoo DB_PASSWORD=odoo ./qa/run_odoo19_validation.sh

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT_DIR"

DB_NAME="${DB_NAME:-odoo19_mig_final}"
DB_HOST="${DB_HOST:-127.0.0.1}"
DB_PORT="${DB_PORT:-5432}"
DB_USER="${DB_USER:-}"
DB_PASSWORD="${DB_PASSWORD:-}"
ENTERPRISE_PATH="${ENTERPRISE_PATH:-enterprise}"

if [[ -z "$DB_USER" || -z "$DB_PASSWORD" ]]; then
  echo "ERROR: set DB_USER and DB_PASSWORD env vars."
  exit 1
fi

if [[ ! -d ".odoo19" ]]; then
  echo "ERROR: .odoo19 folder not found in repo root."
  exit 1
fi

if [[ ! -d "$ENTERPRISE_PATH" ]]; then
  echo "ERROR: enterprise addons path '$ENTERPRISE_PATH' not found."
  echo "Set ENTERPRISE_PATH to the folder that contains hr_payroll."
  exit 1
fi

if [[ ! -d .venv ]]; then
  python3 -m venv .venv
fi

. .venv/bin/activate
pip install -q -U pip wheel setuptools
pip install -q -r .odoo19/requirements.txt

ADDONS_PATH=".odoo19/addons,third-party,$ENTERPRISE_PATH"

echo "[1/3] Installing modules..."
python .odoo19/odoo-bin \
  -d "$DB_NAME" \
  --db_host="$DB_HOST" --db_port="$DB_PORT" --db_user="$DB_USER" --db_password="$DB_PASSWORD" \
  --addons-path="$ADDONS_PATH" \
  -i hr,hr_holidays,hr_attendance,hr_expense,hr_payroll,website,devnix_hr_employee_portal,devnix_hr_employee_portal_expenses \
  --stop-after-init --without-demo=True

echo "[2/3] Updating migrated modules..."
python .odoo19/odoo-bin \
  -d "$DB_NAME" \
  --db_host="$DB_HOST" --db_port="$DB_PORT" --db_user="$DB_USER" --db_password="$DB_PASSWORD" \
  --addons-path="$ADDONS_PATH" \
  -u devnix_hr_employee_portal,devnix_hr_employee_portal_expenses \
  --stop-after-init --without-demo=True

echo "[3/3] Static sanity check done."
echo "Next: execute qa/ODOO19_HR_PAYROLL_RELEASE_CHECKLIST.md for role + device runtime tests."
