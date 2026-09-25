import frappe
from frappe import throw,_
from frappe.utils import date_diff, add_months, today,nowtime,nowdate, format_date, add_days
import datetime
import asyncio
import datetime
import time
import frappe
from frappe.utils import add_days
from datetime import date, datetime,timedelta
from frappe import throw, _
from frappe.exceptions import ValidationError
from frappe.utils import add_years, getdate,add_days
from dateutil.relativedelta import relativedelta
import math
from datetime import datetime, time
from datetime import datetime, timedelta
import calendar
from datetime import datetime

@frappe.whitelist()
def crm_att(doc,method):
    # for sales person crm attendance will be created
    if doc.sales_person == 1:
        new_doc = frappe.new_doc('CRM Attendance')
        new_doc.employee = doc.employee  
        new_doc.emp_name = doc.employee_name
        new_doc.company = doc.company
        new_doc.date = doc.attendance_date
        new_doc.department = doc.department
        new_doc.status = doc.status
        new_doc.attendance = doc.name
        new_doc.save(ignore_permissions=True)


@frappe.whitelist()
def block_attendance(attendance_date,employee):
    # to block attendance of a designation in particular date
    employee_designation = frappe.get_value("Employee",{"name":employee},"designation")
    blocked_date = frappe.db.get_single_value('Block Attendance', 'block_date')
    blocked_designation = frappe.db.get_single_value('Block Attendance', 'designation')
    if employee_designation == blocked_designation and attendance_date == blocked_date:
        frappe.errprint("blocked")
        return 'Blocked'

# import frappe
# from frappe.utils import getdate, today

# def restrict_future_attendance(doc, method):
#     if doc.attendance_date and getdate(doc.attendance_date) > getdate(today()):
#         frappe.throw("Attendance cannot be created for a future date.")



import frappe
from frappe.utils import getdate, today

def restrict_future_attendance(doc, method):
    user_roles = frappe.get_roles(frappe.session.user)

    
    allowed_roles = ["HR Manager","HOD","CEO"]

    if any(role in user_roles for role in allowed_roles):
        return

    if doc.attendance_date and getdate(doc.attendance_date) > getdate(today()):
        frappe.throw("Attendance cannot be created for a future date.")

    if doc.attendance_date and getdate(doc.attendance_date) < getdate(today()):
        frappe.throw("Attendance cannot be created for a past date.")


    

    

    