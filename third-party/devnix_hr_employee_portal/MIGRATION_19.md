# Odoo 19 Migration Notes — devnix_hr_employee_portal

## Status
- Module restored from 18.0 branch into 19.0-staging migration branch.
- Manifest version bumped to `19.0.1.0.0`.

## Compatibility checkpoints (to validate in Odoo 19 runtime)
1. Website portal routes render all templates without traceback.
2. Attendance check-in/out JSON routes still match frontend payload shape.
3. Leave approval actions still map to current HR workflow methods.
4. Payroll batch generation/validation actions still map to payroll API in v19.
5. Security access file and menu/template IDs resolve correctly.
6. Asset bundle paths load in frontend without 404.

## Refactor priorities
- Replace broad `sudo()` usage where possible with explicit permission checks.
- Normalize duplicate imports and legacy logging/print statements.
- Add defensive validation for date/ID payloads in controllers.
- Add migration tests for critical employee self-service flows.
