# Odoo 19 Migration Notes — devnix_hr_employee_portal_expenses

## Status
- Module restored from 18.0 branch into 19.0-staging migration branch.
- Manifest version bumped to `19.0.1.0.0`.

## Compatibility checkpoints (to validate in Odoo 19 runtime)
1. Expense list/detail/create templates render correctly in portal.
2. `hr.expense` field names used in filters/forms still exist in v19.
3. Expense sheet actions (`approve/refuse/post/payment`) map to valid v19 methods.
4. Payment registration (`account.payment.register`) context and flow still valid.
5. Receipt attachment flow creates and links `ir.attachment` correctly.
6. Sidebar integration with base portal module remains intact.

## Refactor priorities
- Harden controller payload validation and type conversion.
- Reduce global `sudo()` usage where not required.
- Add explicit error messages for invalid action transitions.
- Add integration tests for employee + manager expense approval paths.
