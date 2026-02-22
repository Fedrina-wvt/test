# -*- coding: utf-8 -*-
import datetime
import logging
from math import atan2, cos, radians, sin, sqrt

from odoo import _, fields, http
from odoo.addons.web.controllers.home import Home as WebHome
from odoo.exceptions import AccessError, UserError, ValidationError
from odoo.http import request

_logger = logging.getLogger(__name__)


def haversine(lat1, lon1, lat2, lon2):
    lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])
    dlon = lon2 - lon1
    dlat = lat2 - lat1
    a = sin(dlat / 2) ** 2 + cos(lat1) * cos(lat2) * sin(dlon / 2) ** 2
    c = 2 * atan2(sqrt(a), sqrt(1 - a))
    return 6371000 * c


class CustomHome(WebHome):
    def _login_redirect(self, uid, redirect=None):
        return super()._login_redirect(uid, redirect='/')


class HrPortal(http.Controller):
    def _employee(self):
        employee = request.env.user.employee_id
        if not employee:
            raise AccessError(_('No employee profile is linked to this user.'))
        return employee

    def _is_hr_manager(self):
        user = request.env.user
        return user.has_group('hr.group_hr_user') or user.has_group('hr_holidays.group_hr_holidays_manager')

    def _can_manage_payroll(self):
        user = request.env.user
        return user.has_group('hr_payroll.group_hr_payroll_manager') or self._is_hr_manager()

    def _payroll_installed(self):
        return 'hr.payslip' in request.env and 'hr.payslip.run' in request.env

    @staticmethod
    def _to_int(value, default=False):
        try:
            return int(value)
        except (TypeError, ValueError):
            return default

    @staticmethod
    def _to_float(value, default=False):
        try:
            return float(value)
        except (TypeError, ValueError):
            return default

    def _attendance_payload(self, kwargs):
        payload = request.jsonrequest if isinstance(request.jsonrequest, dict) else {}
        payload.update(kwargs or {})
        lat = payload.get('lat')
        lng = payload.get('lng')
        return payload, self._to_float(lat), self._to_float(lng)

    @http.route(['/portal'], type='http', auth='user', csrf=False, website=True)
    def hr_portal(self):
        return request.render('devnix_hr_employee_portal.home_page')

    @http.route(['/portal/attendance/check'], type='http', auth='user', csrf=False, website=True)
    def hr_portal_attendance_check(self):
        attendance = request.env['hr.attendance'].sudo().search([
            ('employee_id', '=', self._employee().id),
        ], limit=1, order='id desc')
        return request.render('devnix_hr_employee_portal.attendance_check', {'records': attendance})

    @http.route(['/portal/attendance/check/create'], type='jsonrpc', auth='user', csrf=False, website=True)
    def hr_portal_attendance_check_create(self, **kwargs):
        _, lat, lng = self._attendance_payload(kwargs)
        employee = self._employee()
        if employee.work_latitude and employee.work_longitude and lat and lng:
            distance = haversine(float(employee.work_latitude), float(employee.work_longitude), lat, lng)
            if distance > 25:
                return {'error': _("You're not in the correct location right now")}

        open_attendance = request.env['hr.attendance'].sudo().search([
            ('employee_id', '=', employee.id),
            ('check_out', '=', False),
        ], limit=1, order='id desc')
        if open_attendance:
            return {'error': _('You are already checked in.')}

        request.env['hr.attendance'].sudo().create({
            'employee_id': employee.id,
            'check_in': fields.Datetime.now(),
            'in_latitude': lat or 0.0,
            'in_longitude': lng or 0.0,
            'latitude': str(lat) if lat else False,
            'longitude': str(lng) if lng else False,
        })
        return {'success': True}

    @http.route(['/portal/attendance/check/check_out'], type='jsonrpc', auth='user', csrf=False, website=True)
    def hr_portal_attendance_check_check_out(self, **kwargs):
        _, lat, lng = self._attendance_payload(kwargs)
        employee = self._employee()
        if employee.work_latitude and employee.work_longitude and lat and lng:
            distance = haversine(float(employee.work_latitude), float(employee.work_longitude), lat, lng)
            if distance > 25:
                return {'error': _("You're not in the correct location right now")}

        last_attendance = request.env['hr.attendance'].sudo().search([
            ('employee_id', '=', employee.id),
            ('check_out', '=', False),
        ], limit=1, order='id desc')
        if not last_attendance:
            return {'error': _('No open attendance found for checkout.')}

        last_attendance.write({
            'check_out': fields.Datetime.now(),
            'out_latitude': lat or 0.0,
            'out_longitude': lng or 0.0,
        })
        return {'success': True}

    @http.route(['/portal/attendance/my'], type='http', auth='user', csrf=False, website=True)
    def hr_portal_attendance_my(self):
        records = request.env['hr.attendance'].sudo().search([
            ('employee_id', '=', self._employee().id),
        ], limit=30, order='id desc')
        return request.render('devnix_hr_employee_portal.attendance_my', {'records': records})

    @http.route(['/portal/attendance/all'], type='http', auth='user', csrf=False, website=True)
    def hr_portal_attendance_all(self, **post):
        domain = []
        limit = 100 if post else 30
        employee_id = self._to_int(post.get('employee_id'))
        if employee_id:
            domain.append(('employee_id', '=', employee_id))
        if post.get('date_from'):
            domain.append(('check_in', '>=', post['date_from']))
        if post.get('date_to'):
            domain.append(('check_in', '<=', post['date_to']))
        records = request.env['hr.attendance'].sudo().search(domain, limit=limit, order='id desc')
        employees = request.env['hr.employee'].sudo().search([])
        return request.render('devnix_hr_employee_portal.attendance_all', {'records': records, 'employees': employees, 'post': post})

    @http.route(['/portal/leaves/my'], type='http', auth='user', csrf=False, website=True)
    def hr_portal_leaves_my(self):
        records = request.env['hr.leave'].sudo().search([
            ('employee_id', '=', self._employee().id),
        ], limit=30, order='id desc')
        return request.render('devnix_hr_employee_portal.leaves_my', {'records': records})

    @http.route(['/portal/leaves/all'], type='http', auth='user', csrf=False, website=True)
    def hr_portal_leaves_all(self, **post):
        domain = []
        limit = 100 if post else 30
        employee_id = self._to_int(post.get('employee_id'))
        if employee_id:
            domain.append(('employee_id', '=', employee_id))
        if post.get('date_from'):
            domain.append(('request_date_from', '>=', post['date_from']))
        if post.get('date_to'):
            domain.append(('request_date_to', '<=', post['date_to']))
        leave_id = self._to_int(post.get('id'))
        if leave_id and post.get('action_type') == 'action_approve':
            if not self._is_hr_manager():
                raise AccessError(_('Only HR/Managers can approve leaves.'))
            request.env['hr.leave'].sudo().browse(leave_id).action_approve()
        records = request.env['hr.leave'].sudo().search(domain, limit=limit, order='id desc')
        employees = request.env['hr.employee'].sudo().search([])
        return request.render('devnix_hr_employee_portal.leaves_all', {'records': records, 'employees': employees, 'post': post})

    @http.route(['/portal/leaves/create'], type='http', auth='user', csrf=False, website=True)
    def hr_portal_leaves_create(self, **post):
        def generate_full_day():
            values = []
            current_time = datetime.datetime.strptime('12:00 AM', '%I:%M %p')
            step = datetime.timedelta(minutes=30)
            hour_value = 0.0
            for _ in range(48):
                values.append((hour_value, current_time.strftime('%I:%M %p').lstrip('0').replace(' 0', ' ')))
                current_time += step
                hour_value += 0.5
            return values

        types = request.env['hr.leave.type'].sudo().search([])
        if post:
            vals = dict(post)
            vals['holiday_status_id'] = int(vals['holiday_status_id'])
            vals['employee_id'] = self._employee().id
            vals['date_from'] = vals['request_date_from']
            vals['request_date_to'] = vals.get('request_date_to') or vals['request_date_from']
            vals['date_to'] = vals['request_date_to']
            for key in ('request_date_from_period', 'request_hour_from', 'request_hour_to'):
                if vals.get(key) == '':
                    vals.pop(key)
            request.env['hr.leave'].sudo().create(vals)
            return request.redirect('/portal/leaves/my')
        return request.render('devnix_hr_employee_portal.leaves_create', {'types': types, 'hours_values': generate_full_day()})

    @http.route(['/portal/payroll/all_batches'], type='http', auth='user', csrf=False, website=True)
    def hr_portal_payroll_all_batches(self, **post):
        if not self._payroll_installed():
            raise UserError(_('Payroll module is not installed.'))
        if not self._can_manage_payroll():
            raise AccessError(_('Only payroll/HR managers can access payroll batches.'))
        domain = []
        limit = 100 if post else 30
        if post.get('date_from'):
            domain.append(('date_start', '>=', post['date_from']))
        if post.get('date_to'):
            domain.append(('date_end', '<=', post['date_to']))
        if post.get('request_type') == 'generate_payslips':
            batch_id = self._to_int(post.get('id'))
            batch = request.env['hr.payslip.run'].sudo().browse(batch_id)
            wizard = request.env['hr.payslip.employees'].with_context(active_id=batch.id).sudo().create({
                'employee_ids': [(6, 0, batch.emp_ids.ids)]
            })
            res = wizard.compute_sheet()
            if isinstance(res, dict) and res.get('params', {}).get('title'):
                raise ValidationError(_(res['params'].get('message')))
            batch.action_validate()
            batch.state = 'close'
            return request.redirect('/portal/payroll/all_batches')
        records = request.env['hr.payslip.run'].sudo().search(domain, limit=limit, order='id desc')
        return request.render('devnix_hr_employee_portal.payroll_all_batches', {'records': records, 'post': post})

    @http.route(['/portal/payroll/create'], type='http', auth='user', csrf=False, website=True)
    def hr_portal_payroll_create(self, **post):
        if not self._payroll_installed():
            raise UserError(_('Payroll module is not installed.'))
        if not self._can_manage_payroll():
            raise AccessError(_('Only payroll/HR managers can create payroll batches.'))
        employees = request.env['hr.employee'].sudo().search([])
        departments = request.env['hr.department'].sudo().search([])
        nationalities = request.env['res.country'].sudo().search([])
        if post:
            emp_ids = [int(v) for v in request.httprequest.form.getlist('emp_ids') if v]
            department_ids = [int(v) for v in request.httprequest.form.getlist('department_ids') if v]
            nationality_ids = [int(v) for v in request.httprequest.form.getlist('nationality_ids') if v]

            domain = []
            if emp_ids:
                domain.append(('id', 'in', emp_ids))
            if department_ids:
                domain.append(('department_id', 'in', department_ids))
            if nationality_ids:
                domain.append(('country_id', 'in', nationality_ids))

            vals = dict(post)
            vals['emp_ids'] = [(6, 0, request.env['hr.employee'].sudo().search(domain).ids)]
            vals.pop('department_ids', None)
            vals.pop('nationality_ids', None)
            if vals.get('is_all_employees'):
                vals['emp_ids'] = [(6, 0, request.env['hr.employee'].sudo().search([]).ids)]
                vals.pop('is_all_employees')
            request.env['hr.payslip.run'].sudo().create(vals)
            return request.redirect('/portal/payroll/all_batches')
        return request.render('devnix_hr_employee_portal.payroll_create', {
            'employees': employees,
            'departments': departments,
            'nationalities': nationalities,
        })

    @http.route(['/portal/payroll/my'], type='http', auth='user', csrf=False, website=True)
    def hr_portal_payroll_my(self):
        if not self._payroll_installed():
            raise UserError(_('Payroll module is not installed.'))
        records = request.env['hr.payslip'].sudo().search([
            ('employee_id', '=', self._employee().id),
            ('state', 'in', ['done', 'paid'])
        ], limit=30, order='id desc')
        return request.render('devnix_hr_employee_portal.payroll_my', {'records': records})

    @http.route(['/portal/payroll/view/<id>'], type='http', auth='user', csrf=False, website=True)
    def hr_portal_payroll_view_record(self, id):
        if not self._payroll_installed():
            raise UserError(_('Payroll module is not installed.'))
        record = request.env['hr.payslip'].sudo().browse(int(id))
        if not record.exists():
            raise UserError(_('Payslip not found.'))
        if not self._can_manage_payroll() and record.employee_id != self._employee():
            raise AccessError(_('You are not allowed to view this payslip.'))
        return request.render('devnix_hr_employee_portal.payroll_view', {'record': record})

    @http.route(['/portal/payroll/all', '/portal/payroll/batch/<id>'], type='http', auth='user', csrf=False, website=True)
    def hr_portal_payroll_all(self, id=False, **post):
        if not self._payroll_installed():
            raise UserError(_('Payroll module is not installed.'))
        if not self._can_manage_payroll():
            raise AccessError(_('Only payroll/HR managers can view all payslips.'))
        domain = []
        limit = 100 if post else 30
        employee_id = self._to_int(post.get('employee_id'))
        if employee_id:
            domain.append(('employee_id', '=', employee_id))
        if post.get('date_from'):
            domain.append(('date_from', '>=', post['date_from']))
        if post.get('date_to'):
            domain.append(('date_to', '<=', post['date_to']))
        if id:
            domain.append(('payslip_run_id', '=', int(id)))
        records = request.env['hr.payslip'].sudo().search(domain, limit=limit, order='id desc')
        employees = request.env['hr.employee'].sudo().search([])
        return request.render('devnix_hr_employee_portal.payroll_all', {'records': records, 'employees': employees, 'post': post})

    @http.route(['/portal/employees/employees'], type='http', auth='user', csrf=False, website=True)
    def hr_portal_employees_employees(self):
        records = request.env['hr.employee'].sudo().search([])
        return request.render('devnix_hr_employee_portal.employees_employees', {'records': records})
