# -*- coding: utf-8 -*-
import base64

from odoo import _, http
from odoo.exceptions import AccessError, UserError
from odoo.http import request


class HrPortal(http.Controller):
    def _employee(self):
        employee = request.env.user.employee_id
        if not employee:
            raise AccessError(_('No employee profile is linked to this user.'))
        return employee

    @staticmethod
    def _to_int(value, default=False):
        try:
            return int(value)
        except (TypeError, ValueError):
            return default

    def _can_manage_expense(self, expense):
        return bool(expense and expense.sheet_id and expense.sheet_id.portal_can_approve())

    @http.route(['/portal/expenses/my'], type='http', auth='user', csrf=False, website=True)
    def hr_portal_expenses_my(self, **post):
        records = request.env['hr.expense'].sudo().search([
            ('employee_id', '=', self._employee().id),
        ], limit=30, order='id desc')
        expense_id = self._to_int(post.get('id'))
        if expense_id and post.get('action_type') == 'action_submit':
            record = request.env['hr.expense'].sudo().browse(expense_id)
            if not record.exists() or record.employee_id != self._employee():
                raise AccessError(_('You can only submit your own expenses.'))
            record.action_submit()
        return request.render('devnix_hr_employee_portal_expenses.expenses_my', {'records': records})

    @http.route(['/portal/expenses/details/<expense_id>'], type='http', auth='user', csrf=False, website=True)
    def hr_portal_expenses_details(self, expense_id, **post):
        record = request.env['hr.expense'].sudo().browse(int(expense_id))
        if not record.exists():
            raise UserError(_('Expense not found.'))
        if record.employee_id != self._employee() and not self._can_manage_expense(record):
            raise AccessError(_('You are not allowed to access this expense.'))
        journals = request.env['account.journal'].sudo().search([
            ('company_id', 'in', [request.env.company.id, False]),
            ('type', '=', 'purchase'),
        ])
        bank_cash = request.env['account.journal'].sudo().search([
            ('company_id', 'in', [request.env.company.id, False]),
            ('type', 'in', ['bank', 'cash']),
        ])
        expense_id_post = self._to_int(post.get('id'))
        if expense_id_post:
            record = request.env['hr.expense'].sudo().browse(expense_id_post)
            action = post.get('action_type')
            if action in ('action_approve', 'action_refuse', 'action_post', 'action_pay') and not self._can_manage_expense(record):
                raise AccessError(_('Only expense managers can perform this action.'))
            if action == 'action_approve':
                record.action_approve()
            elif action == 'action_refuse':
                record.action_refuse()
            elif action == 'action_post':
                record.action_post()
            elif action == 'action_pay':
                record.action_pay()
        return request.render('devnix_hr_employee_portal_expenses.expenses_details', {'record': record, 'journals': journals, 'bank_cash': bank_cash})

    @http.route(['/portal/expenses/all'], type='http', auth='user', csrf=False, website=True)
    def hr_portal_expenses_all(self, **post):
        employee = self._employee()
        domain = [('state', 'in', ['submitted', 'approved', 'posted', 'paid', 'in_payment'])]
        if not employee.see_all_expenses:
            domain.append(('employee_id', '=', employee.id))
        limit = 100 if post else 30
        employee_id = self._to_int(post.get('employee_id'))
        if employee_id:
            domain.append(('employee_id', '=', employee_id))
        if post.get('date_from'):
            domain.append(('date', '>=', post['date_from']))
        if post.get('date_to'):
            domain.append(('date', '<=', post['date_to']))
        expense_id = self._to_int(post.get('id'))
        if expense_id:
            record = request.env['hr.expense'].sudo().browse(expense_id)
            if not self._can_manage_expense(record):
                raise AccessError(_('Only expense managers can approve/refuse expenses.'))
            if post.get('action_type') == 'action_approve':
                record.action_approve()
            elif post.get('action_type') == 'action_refuse':
                record.action_refuse()
        records = request.env['hr.expense'].sudo().search(domain, limit=limit, order='id desc')
        employees = request.env['hr.employee'].sudo().search([])
        return request.render('devnix_hr_employee_portal_expenses.expenses_all', {'records': records, 'employees': employees, 'post': post})

    @http.route(['/portal/expenses/create'], type='http', auth='user', csrf=False, website=True)
    def hr_portal_expenses_create(self, **post):
        categories = request.env['product.product'].sudo().search([
            ('can_be_expensed', '=', True),
            ('detailed_type', '=', 'service'),
            ('company_id', 'in', [request.env.company.id, False]),
        ])
        taxes = request.env['account.tax'].sudo().search([
            ('type_tax_use', '=', 'purchase'),
            ('company_id', 'in', [request.env.company.id, False]),
        ])
        if post:
            vals = dict(post)
            vals['product_id'] = int(vals['product_id'])
            vals['employee_id'] = request.env.user.employee_id.id
            vals['tax_ids'] = [(6, 0, [int(t) for t in request.httprequest.form.getlist('tax_ids') if t])]

            attachment = False
            upload = post.get('attach_receipt')
            if upload:
                content = upload.read()
                attachment = request.env['ir.attachment'].sudo().create({
                    'name': upload.filename,
                    'res_name': upload.filename,
                    'type': 'binary',
                    'datas': base64.b64encode(content),
                })

            vals.pop('attach_receipt', None)
            expense = request.env['hr.expense'].sudo().create(vals)
            if attachment:
                attachment.write({'res_model': 'hr.expense', 'res_id': expense.id})
            return request.redirect('/portal/expenses/my')
        return request.render('devnix_hr_employee_portal_expenses.expenses_create', {'categories': categories, 'taxes': taxes})
