from email import message
import frappe
from frappe import _
import datetime, math
from erpnext.payroll.doctype.payroll_entry.payroll_entry import PayrollEntry
from frappe.utils import cstr, add_days, date_diff,format_datetime,ceil,flt
from frappe.utils import (getdate, cint, add_months, date_diff, add_days,nowdate, get_datetime_str, cstr, get_datetime, now_datetime, format_datetime, format_date,get_time)
from erpnext.hr.doctype.job_applicant.job_applicant import JobApplicant

# class PayrollEntry(PayrollEntry):
# 	pass
	# def on_submit(self):
	# 	frappe.errprint('frappe.errprint("INACTIVE")')
	# 	employees = [emp.employee for emp in self.employees]
	# 	inactive_employees = []
	# 	for emp in employees:
	# 		employee_doc = frappe.get_doc("Employee", emp)
	# 		if employee_doc.status == "Inactive":
	# 			inactive_employees.append(emp)
	# 	if inactive_employees:
	# 		frappe.errprint("INACTIVE")
	# 		inactive_emp_numbers = ", ".join(inactive_employees)
	# 		frappe.throw(_("Employee(s) with inactive state found: <b>{0}</b> .Mark them left and try to run Payroll Entry").format(inactive_emp_numbers))


class JobApplicant(JobApplicant):
	def autoname(self):
		print("Welcome")

	def check_email_id_is_unique(self):
		print("Welcome")