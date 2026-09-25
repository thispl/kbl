from email import message
import frappe
from frappe import _
import datetime, math
from hrms.payroll.doctype.payroll_entry.payroll_entry import PayrollEntry
from frappe.utils import cstr, add_days, date_diff,format_datetime,ceil,flt
from frappe.utils import (getdate, cint, add_months, date_diff, add_days,nowdate, get_datetime_str, cstr, get_datetime, now_datetime, format_datetime, format_date,get_time)
from hrms.hr.doctype.job_applicant.job_applicant import JobApplicant
from hrms.payroll.doctype.salary_slip.salary_slip import SalarySlip
from hrms.hr.doctype.employee_attendance_tool.employee_attendance_tool import EmployeeAttendanceTool
from hrms.hr.doctype.leave_application.leave_application import LeaveApplication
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

# class CustomEmployeeAttendanceTool(EmployeeAttendanceTool):
	
# 	frappe.errprint("Hiiii11")
# 	def get_employees1(self, filters=None):
# 		frappe.errprint("Hiiii")
# 		employees = super().get_employees1(filters)
# 		default_emp = "123456"

# 		# if default_emp not in employees:
# 		employees.append(default_emp)

# 		return employees


class CustomSalarySlip(SalarySlip):	
	def get_date_details(self):
		if self.deductions:
			for i in self.deductions:
				if i.salary_component=="Employee State Insurance":
					i.amount=ceil(i.amount) 



class CustomLeaveApplication(LeaveApplication):

    def notify_employee(self):
        employee = frappe.get_cached_doc("Employee", self.employee)

        if employee.status == "Left":
            return

        if employee.user_id:
            enabled = frappe.db.get_value("User", employee.user_id, "enabled")
            if not enabled:
                return

        super().notify_employee()