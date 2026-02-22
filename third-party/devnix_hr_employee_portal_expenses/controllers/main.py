# -*- coding: utf-8 -*-
from datetime import datetime, date, timedelta
from datetime import date, datetime, time
import json
import logging
from odoo import http, tools, fields

from odoo import http, fields
from odoo.addons.web.controllers.home import Home as WebHome
from odoo.http import request
import base64

_logger = logging.getLogger(__name__)


class HrPortal(http.Controller):
    @http.route(['/portal/expenses/my'], type='http', auth="user", cors="*",
                csrf=False, website=True)
    def hr_portal_expenses_my(self, **post):
        records = request.env['hr.expense'].sudo().search([
            ('employee_id', '=', request.env.user.employee_id.id),
        ], limit=30, order='id desc')
        if post.get('id'):
            record = request.env['hr.expense'].sudo().browse(int(post['id']))
            if post.get('action_type') == 'action_submit_expenses':
                record.action_submit_expenses()
            if post.get('action_type') == 'action_submit_sheet':
                record.sheet_id.action_submit_sheet()
        return request.render('devnix_hr_employee_portal_expenses.expenses_my', {'records': records})

    @http.route(['/portal/expenses/details/<expense_id>'], type='http', auth="user", cors="*",
                csrf=False, website=True)
    def hr_portal_expenses_details(self, expense_id, **post):
        record = request.env['hr.expense'].sudo().browse(int(expense_id))
        journals = request.env['account.journal'].sudo().search([
            ('company_id','in',[request.env.company.id,False]),
            ('type','=','purchase'),
        ])
        bank_cash = request.env['account.journal'].sudo().search([
            ('company_id','in',[request.env.company.id,False]),
            ('type','in',['bank','cash']),
        ])
        if post.get('id'):
            record = request.env['hr.expense'].sudo().browse(int(post['id']))
            if post.get('action_type') == 'action_sheet_move_create':
                record.sheet_id.employee_journal_id = int(post.get('employee_journal_id'))
                record.sheet_id.action_sheet_move_create()
            if post.get('action_type') == 'action_register_payment':
                request.env['account.payment.register'].with_context(active_model='account.move',active_ids=record.sheet_id.account_move_ids.ids).create({
                    'payment_date': fields.Datetime.now(),
                    'journal_id': int(post.get('journal_id'))
                })._create_payments()

                record.sheet_id.action_register_payment()
            if post.get('action_type') == 'action_refuse_expense_sheets':
                record.sheet_id.action_refuse_expense_sheets()
        return request.render('devnix_hr_employee_portal_expenses.expenses_details', {'record': record, 'journals': journals, 'bank_cash': bank_cash})

    @http.route(['/portal/expenses/all'], type='http', auth="user", cors="*",
                csrf=False, website=True)
    def hr_portal_expenses_all(self, **post):
        domain = [('sheet_id.state','in',['submit','approve','post'])]
        limit = 100 if post else 30
        if post.get('employee_id'):
            domain.append(('employee_id','=',int(post.get('employee_id'))))
        if post.get('date_from'):
            domain.append(('request_date_from','>=',post.get('date_from')))
        if post.get('date_to'):
            domain.append(('request_date_to','<=',post.get('date_to')))
        if post.get('id'):
            record = request.env['hr.expense'].sudo().browse(int(post['id']))
            if post.get('action_type') == 'action_approve_expense_sheets':
                record.sheet_id.action_approve_expense_sheets()
            if post.get('action_type') == 'action_refuse_expense_sheets':
                record.sheet_id.action_refuse_expense_sheets()
        records = request.env['hr.expense'].sudo().search(domain, limit=limit, order='id desc')
        employees = request.env['hr.employee'].sudo().search([])
        return request.render('devnix_hr_employee_portal_expenses.expenses_all', {'records': records, 'employees': employees, 'post': post})

    @http.route(['/portal/expenses/create'], type='http', auth="user", cors="*",
                csrf=False, website=True)
    def hr_portal_expenses_create(self, **post):
        categories = request.env['product.product'].sudo().search([
            ('can_be_expensed','=', True),
            ('type','=', 'service'),
            ('company_id','in', [request.env.company.id, False]),
        ])
        taxes = request.env['account.tax'].sudo().search([
            ('type_tax_use','=', 'purchase'),
            ('company_id','in', [request.env.company.id, False]),
        ])
        if post:
            post['product_id'] = int(post['product_id'])
            tax_ids_str = request.httprequest.form.getlist('tax_ids')
            post['tax_ids'] = [int(tax) for tax in tax_ids_str if tax != '']

            attachment = False
            if post.get('attach_receipt', False):
                attachments = request.env['ir.attachment']
                name = post.get('attach_receipt').filename
                file = post.get('attach_receipt')
                attachment = file.read()
                attachment = attachments.sudo().create({
                    'name': name,
                    'res_name': name,
                    'type': 'binary',
                    'datas': base64.b64encode(attachment),
                })

            del post['attach_receipt']
            expense = request.env['hr.expense'].sudo().create(post)
            if attachment:
                attachment.write({
                    'res_model': 'hr.expense',
                    'res_id': expense.id,
                })
            return request.redirect('/portal/expenses/my')
        return request.render('devnix_hr_employee_portal_expenses.expenses_create', {
            'categories': categories,
            'taxes': taxes,
        })
