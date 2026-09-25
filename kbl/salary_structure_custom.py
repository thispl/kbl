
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
def sal_structure(doc,method):
    # update the salary structure in employee while submitting assignment
    # employees = frappe.get_all("Employee", {'status': 'Active'}, ["*"])
    # for employee in employees:
    #     # print(employee.name)
    #     salary_structure_assignment = frappe.db.sql("""
    #         SELECT name,salary_structure
    #         FROM `tabSalary Structure Assignment`
    #         WHERE docstatus = 1 AND employee = %s 
    #         ORDER BY from_date DESC
    #         LIMIT 1
    #     """ % frappe.db.escape(employee.name), as_dict=True)
        
    #     if salary_structure_assignment:
    #         ss_name = salary_structure_assignment[0]['salary_structure']
    #         print(ss_name)
    frappe.db.set_value("Employee", doc.employee, 'salary_structure', doc.salary_structure)
