# Odoo 19 HR/Payroll Release Readiness Checklist

Project: devnix portal migration (v18 → v19)  
Branch: `feat-odoo19-devnix-migration`

## 0) Prerequisites
- Odoo 19 community source available
- Enterprise addon source available with `hr_payroll`
- PostgreSQL DB creds with create/use rights
- Addons path includes:
  - `.odoo19/addons`
  - `third-party`
  - `enterprise`

---

## 1) Environment setup

```bash
# from repo root
python3 -m venv .venv
. .venv/bin/activate
pip install -U pip wheel setuptools
pip install -r .odoo19/requirements.txt

# create db if needed (example)
createdb odoo19_mig_final

# install modules
python .odoo19/odoo-bin \
  -d odoo19_mig_final \
  --db_host=127.0.0.1 --db_user=<DB_USER> --db_password=<DB_PASSWORD> \
  --addons-path=.odoo19/addons,third-party,enterprise \
  -i hr,hr_holidays,hr_attendance,hr_expense,hr_payroll,website,devnix_hr_employee_portal,devnix_hr_employee_portal_expenses \
  --stop-after-init --without-demo=True

# update pass
python .odoo19/odoo-bin \
  -d odoo19_mig_final \
  --db_host=127.0.0.1 --db_user=<DB_USER> --db_password=<DB_PASSWORD> \
  --addons-path=.odoo19/addons,third-party,enterprise \
  -u devnix_hr_employee_portal,devnix_hr_employee_portal_expenses \
  --stop-after-init --without-demo=True
```

---

## 2) Role matrix
Create test users:
- Employee user (no manager rights)
- Manager/HR user
- Admin user

Validate each test below for all relevant roles.

---

## 3) Functional tests (Desktop + Mobile)

### A. Attendance
- [ ] Employee can check-in/out from portal
- [ ] Invalid employee_id cannot manipulate others
- [ ] Manager/Admin can view expected records only

### B. Leaves
- [ ] Employee can view/create own leave request
- [ ] Manager/HR can approve/reject
- [ ] Employee cannot approve/reject others

### C. Payroll (hr_payroll present)
- [ ] Employee can view only own payslips
- [ ] Employee cannot access other payslip IDs directly (IDOR test)
- [ ] Manager/HR can access payroll all/create/batches routes
- [ ] Non-manager cannot access manager payroll routes
- [ ] Payroll batch generation works without traceback

### D. Expenses
- [ ] Employee can create/view own expenses
- [ ] Expense details route enforces ownership/role checks
- [ ] Manager/HR can approve/refuse/post/pay as expected
- [ ] Employee cannot run manager-only expense actions
- [ ] All-expenses list respects role gate

### E. UI/Responsive
Desktop (>=1280px):
- [ ] All portal menu links visible and functional
- [ ] Forms submit and render feedback/errors clearly

Mobile (375x812 and 390x844):
- [ ] Navigation usable, no clipped critical controls
- [ ] Payroll/expense details pages readable and actionable
- [ ] No blocking layout overflow on key pages

---

## 4) Security/authorization probes
- [ ] Try direct URL access to another employee payslip/expense/leave item
- [ ] Try manager actions from employee user (approve/refuse/post/pay)
- [ ] Ensure 403/redirect/safe denial behavior (no traceback)

---

## 5) Logs and error gate
- [ ] No Python traceback in Odoo logs during all tests
- [ ] No access-control warnings indicating privilege escalation
- [ ] No unresolved missing model/field errors

---

## 6) Release gate decision
- **GO**: all critical auth + payroll + expense + leave tests pass on desktop and mobile
- **CONDITIONAL GO**: only non-critical UI issues remain with agreed remediation plan
- **NO-GO**: any auth bypass, payroll data leak, or runtime traceback in core flows

---

## 7) Output template (for final signoff)
- Environment hash (commit SHA + module versions)
- Pass/fail by test section
- Defects with severity + owner + ETA
- Final gate decision (Go / Conditional Go / No-Go)
