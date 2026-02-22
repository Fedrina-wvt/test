# -*- coding: utf-8 -*-
from datetime import datetime, date, timedelta
from datetime import date, datetime, time
import json
import logging
from odoo import http, tools, fields, _
from odoo.exceptions import ValidationError

from odoo import http
from odoo.addons.web.controllers.home import Home as WebHome
from odoo.http import request
import datetime

_logger = logging.getLogger(__name__)
from math import radians, sin, cos, sqrt, atan2

def haversine(lat1, lon1, lat2, lon2):
    """
    Calculate the great circle distance between two points
    on the earth (specified in decimal degrees)
    """
    # Convert latitude and longitude from degrees to radians
    lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])

    # Haversine formula
    dlon = lon2 - lon1
    dlat = lat2 - lat1
    a = sin(dlat / 2) ** 2 + cos(lat1) * cos(lat2) * sin(dlon / 2) ** 2
    c = 2 * atan2(sqrt(a), sqrt(1 - a))
    radius_of_earth = 6371000  # Radius of Earth in meters
    distance = radius_of_earth * c

    return distance

class CustomHome(WebHome):
    def _login_redirect(self, uid, redirect=None):
        redirect = '/'
        return super(CustomHome, self)._login_redirect(uid, redirect=redirect)


class HrPortal(http.Controller):
    @http.route(['/portal'], type='http', auth="user", cors="*",
                csrf=False, website=True)
    def hr_portal(self):
        return request.render('devnix_hr_employee_portal.home_page')

    @http.route(['/portal/attendance/check'], type='http', auth="user", cors="*",
                csrf=False, website=True)
    def hr_portal_attendance_check(self):
        attendances = request.env['hr.attendance'].sudo().search([
            ('employee_id', '=', request.env.user.employee_id.id),
        ], limit=1, order='id desc')
        return request.render('devnix_hr_employee_portal.attendance_check', {
            'records': attendances
        })

    @http.route(['/portal/attendance/check/create'], type='json', auth="user", cors="*",
                csrf=False, website=True)
    def hr_portal_attendance_check_create(self):
        raw_data = request.httprequest.data
        post = json.loads(raw_data)
        location_error = False
        if request.env.user.employee_id.work_latitude and request.env.user.employee_id.work_longitude:
            distance = haversine(float(request.env.user.employee_id.work_latitude), float(request.env.user.employee_id.work_longitude), float(post.get('lat')), float(post.get('lng')))
            if distance > 25:
                location_error = True
        if location_error:
            return {'error': "You're not in the correct location right now"}
        attendances = request.env['hr.attendance'].sudo().create({
            'employee_id': request.env.user.employee_id.id,
            'check_in': fields.Datetime.now(),
            'latitude': post.get('lat'),
            'longitude': post.get('lng'),
        })
        _logger.info("XXX %s" % post)
        return {"success": True}

    @http.route(['/portal/attendance/check/check_out'], type='json', auth="user", cors="*",
                csrf=False, website=True)
    def hr_portal_attendance_check_check_out(self, **post):
        location_error = False
        if request.env.user.employee_id.work_latitude and request.env.user.employee_id.work_longitude:
            distance = haversine(float(request.env.user.employee_id.work_latitude), float(request.env.user.employee_id.work_longitude), float(post.get('lat')), float(post.get('lng')))
            if distance > 25:
                location_error = True
        if location_error:
            return {'error': "You're not in the correct location right now"}
        last_attendance = request.env['hr.attendance'].sudo().search([
            ('employee_id', '=', request.env.user.employee_id.id),
        ], limit=1, order='id desc')
        last_attendance.check_out = fields.Datetime.now()
        return {"success": True}

    @http.route(['/portal/attendance/my'], type='http', auth="user", cors="*",
                csrf=False, website=True)
    def hr_portal_attendance_my(self):
        records = request.env['hr.attendance'].sudo().search([
            ('employee_id', '=', request.env.user.employee_id.id),
        ], limit=30, order='id desc')
        return request.render('devnix_hr_employee_portal.attendance_my', {'records': records})

    @http.route(['/portal/attendance/all'], type='http', auth="user", cors="*",
                csrf=False, website=True)
    def hr_portal_attendance_all(self, **post):
        domain = []
        limit = 100 if post else 30
        if post.get('employee_id'):
            domain.append(('employee_id','=',int(post.get('employee_id'))))
        if post.get('date_from'):
            domain.append(('check_in','>=',post.get('date_from')))
        if post.get('date_to'):
            domain.append(('check_in','<=',post.get('date_to')))
        records = request.env['hr.attendance'].sudo().search(domain, limit=limit, order='id desc')
        employees = request.env['hr.employee'].sudo().search([])
        return request.render('devnix_hr_employee_portal.attendance_all', {'records': records, 'employees': employees, 'post': post})

    @http.route(['/portal/leaves/my'], type='http', auth="user", cors="*",
                csrf=False, website=True)
    def hr_portal_leaves_my(self):
        records = request.env['hr.leave'].sudo().search([
            ('employee_id', '=', request.env.user.employee_id.id),
        ], limit=30, order='id desc')
        return request.render('devnix_hr_employee_portal.leaves_my', {'records': records})

    @http.route(['/portal/leaves/all'], type='http', auth="user", cors="*",
                csrf=False, website=True)
    def hr_portal_leaves_all(self, **post):
        domain = []
        limit = 100 if post else 30
        if post.get('employee_id'):
            domain.append(('employee_id','=',int(post.get('employee_id'))))
        if post.get('date_from'):
            domain.append(('request_date_from','>=',post.get('date_from')))
        if post.get('date_to'):
            domain.append(('request_date_to','<=',post.get('date_to')))
        if post.get('id'):
            record = request.env['hr.leave'].sudo().browse(int(post['id']))
            if post.get('action_type') == 'action_approve':
                record.sudo().action_approve()
            if post.get('action_type') == 'action_validate':
                record.sudo().action_validate()
        records = request.env['hr.leave'].sudo().search(domain, limit=limit, order='id desc')
        employees = request.env['hr.employee'].sudo().search([])
        return request.render('devnix_hr_employee_portal.leaves_all', {'records': records, 'employees': employees, 'post': post})

    @http.route(['/portal/leaves/create'], type='http', auth="user", cors="*",
                csrf=False, website=True)
    def hr_portal_leaves_create(self, **post):
        def generate_full_day():
            hours_values = []
            current_time = datetime.datetime.strptime("12:00 AM", "%I:%M %p")
            time_increment = datetime.timedelta(minutes=30)
            half_hour_value = 0.0

            for _ in range(48):  # 24 hours * 2 (half-hour increments)
                time_label = current_time.strftime("%I:%M %p").lstrip("0").replace(" 0", " ")
                hours_values.append((half_hour_value, time_label))
                current_time += time_increment
                half_hour_value += 0.5
            print(hours_values)
            return hours_values

        types = request.env['hr.leave.type'].sudo().search([])
        hours_values = generate_full_day()
        print(post)
        if post:
            post['holiday_status_id'] = int(post['holiday_status_id'])
            post['employee_id'] = request.env.user.employee_id.id
            post['date_from'] = post['request_date_from']
            if post['request_date_to'] != "":
                post['date_to'] = post['request_date_to']
            else:
                post['request_date_to'] = post['request_date_from']
                post['date_to'] = post['request_date_from']
            if post.get('request_date_from_period') == '':
                del post['request_date_from_period']
            if post.get('request_hour_from') == '':
                del post['request_hour_from']
            if post.get('request_hour_to') == '':
                del post['request_hour_to']
            request.env['hr.leave'].sudo().create(post)
            return request.redirect('/portal/leaves/my')
        return request.render('devnix_hr_employee_portal.leaves_create', {
            'types': types,
            'hours_values': hours_values
        })


    @http.route(['/portal/payroll/all_batches'], type='http', auth="user", cors="*",
                csrf=False, website=True)
    def hr_portal_payroll_all_batches(self, **post):
        domain = []
        limit = 100 if post else 30
        if post.get('date_from'):
            domain.append(('date_start','>=',post.get('date_from')))
        if post.get('date_to'):
            domain.append(('date_end','<=',post.get('date_to')))
        if post.get('request_type') == 'generate_payslips':
            batch_id = request.env['hr.payslip.run'].sudo().browse(int(post.get('id')))
            generate_payslip = request.env['hr.payslip.employees'].with_context(active_id=int(post.get('id'))).sudo().create({
                'employee_ids': [(6,0,batch_id.emp_ids.ids)]
            })
            generate_payslip.compute_sheet()
            if generate_payslip.compute_sheet() is not None and generate_payslip.compute_sheet().get('params') is not None and generate_payslip.compute_sheet().get('params').get('title'):
                raise ValidationError(_(generate_payslip.compute_sheet().get('params').get('message')))
            batch_id.action_validate()
            print(batch_id.slip_ids)
            batch_id.state = 'close'
            return request.redirect('/portal/payroll/all_batches')
        records = request.env['hr.payslip.run'].sudo().search(domain, limit=limit, order='id desc')
        return request.render('devnix_hr_employee_portal.payroll_all_batches', {'records': records, 'post': post})


    @http.route(['/portal/payroll/create'], type='http', auth="user", cors="*",
                csrf=False, website=True)
    def hr_portal_payroll_create(self, **post):
        employees = request.env['hr.employee'].sudo().search([])
        departments = request.env['hr.department'].sudo().search([])
        nationalities = request.env['res.country'].sudo().search([])
        if post:
            emp_ids_str = request.httprequest.form.getlist('emp_ids')
            department_ids_str = request.httprequest.form.getlist('department_ids')
            nationality_ids_str = request.httprequest.form.getlist('nationality_ids')

            emp_ids = [int(emp_id) for emp_id in emp_ids_str if emp_id != '']
            department_ids = [int(department_id) for department_id in department_ids_str if department_id != '']
            nationality_ids = [int(nationality_id) for nationality_id in nationality_ids_str if nationality_id != '']
            emp_domain = [('id','in',emp_ids)]
            if department_ids:
                emp_domain = ['|'] + emp_domain + [('department_id','in', department_ids)]
                del post['department_ids']
            if nationality_ids:
                emp_domain = ['|'] + emp_domain + [('country_id','in', nationality_ids)]
                del post['nationality_ids']
            print("DOMAIN >>> ", emp_domain)
            post['emp_ids'] = [(6, 0, request.env['hr.employee'].sudo().search(emp_domain).ids)]
            if post.get('is_all_employees'):
                post['emp_ids'] = [(6,0,request.env['hr.employee'].sudo().search([]).ids)]
                del post['is_all_employees']
            request.env['hr.payslip.run'].sudo().create(post)
            return request.redirect('/portal/payroll/all_batches')
        return request.render('devnix_hr_employee_portal.payroll_create', {
            'employees': employees,
            'departments': departments,
            'nationalities': nationalities,
        })


    @http.route(['/portal/payroll/my'], type='http', auth="user", cors="*",
                csrf=False, website=True)
    def hr_portal_payroll_my(self):
        records = request.env['hr.payslip'].sudo().search([
            ('employee_id', '=', request.env.user.employee_id.id),
            ('state', 'in', ['done','paid'])
        ], limit=30, order='id desc')
        return request.render('devnix_hr_employee_portal.payroll_my', {'records': records})

    @http.route(['/portal/payroll/view/<id>'], type='http', auth="user", cors="*",
                csrf=False, website=True)
    def hr_portal_payroll_view_record(self, id):
        record = request.env['hr.payslip'].sudo().browse(int(id))
        return request.render('devnix_hr_employee_portal.payroll_view', {'record': record})

    @http.route(['/portal/payroll/all','/portal/payroll/batch/<id>'], type='http', auth="user", cors="*",
                csrf=False, website=True)
    def hr_portal_payroll_all(self, id=False, **post):
        domain = []
        limit = 100 if post else 30
        if post.get('employee_id'):
            domain.append(('employee_id','=',int(post.get('employee_id'))))
        if post.get('date_from'):
            domain.append(('date_from','>=',post.get('date_from')))
        if post.get('date_to'):
            domain.append(('date_to','<=',post.get('date_to')))
        if id:
            domain.append(('payslip_run_id','=', int(id)))

        records = request.env['hr.payslip'].sudo().search(domain, limit=limit, order='id desc')
        employees = request.env['hr.employee'].sudo().search([])
        return request.render('devnix_hr_employee_portal.payroll_all', {'records': records, 'employees': employees, 'post': post})

    @http.route(['/portal/employees/employees'], type='http', auth="user", cors="*",
                csrf=False, website=True)
    def hr_portal_employees_employees(self):
        records = request.env['hr.employee'].sudo().search([])
        return request.render('devnix_hr_employee_portal.employees_employees', {'records': records})

