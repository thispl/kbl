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
def create_employee_onboarding(doc,method):
    # create employee onboarding document when job applicant is present
    if doc.job_applicant:
        emp_onboarding = frappe.new_doc('Employee Onboarding')
        emp_onboarding_template = frappe.get_all('Employee Boarding Activity',{'parent':"HR-EMP-ONT-00003"},['activity_name'])
        emp_onboarding.update({
            "job_applicant": doc.job_applicant,
            "employee_name":doc.employee_name,
            "employee":doc.name,
            "boarding_status":"In Process",
            "job_offer": frappe.get_value("Job Offer",{'job_applicant':doc.job_applicant},['name']),
            "employee_onboarding_template": "HR-EMP-ONT-00003",
            "boarding_begins_on":doc.date_of_joining
        })
        for activity in emp_onboarding_template:
            emp_onboarding.append('activities', {
                "activity_name": activity.activity_name
            })
        emp_onboarding.save(ignore_permissions=True)

@frappe.whitelist()
def create_salary_structure_assignment(doc, method):
   if doc.name and doc.salary_structure:
       if frappe.db.exists("Salary Structure",{'name':doc.salary_structure,'is_active':'Yes','docstatus':1}):
        #    structure = frappe.db.get_value("Salary Structure",{'name':doc.designation},'name')
           assignment = frappe.new_doc("Salary Structure Assignment")
           assignment.employee =  doc.name
           assignment.employee_name = doc.employee_name
           assignment.department = doc.department
           assignment.desigantion = doc.designation
           assignment.company = doc.company
           assignment.salary_structure = doc.salary_structure
           assignment.from_date = doc.date_of_joining
           assignment.base = doc.basic
           assignment.save(ignore_permissions=True)
           assignment.submit()

@frappe.whitelist()
def update_user(doc,method):
    # update role profile to employee on every update in employee
    if doc.user_id:
        user = frappe.get_doc('User',doc.user_id)
        user.role_profile_name = 'Employee'
        user.username = doc.name
        user.save(ignore_permissions=True)
        frappe.db.commit()

@frappe.whitelist()
def employee_validate(doc, method):
    # 1. Cannot select both position_code and temp_code
    if doc.position_code and doc.temp_code:
        frappe.throw("You can select either Position Code or Temp Code, not both.")

    # 2. Temp Code checks
    if doc.temp_code:
        temp = frappe.get_doc("Temp Code", doc.temp_code)
        position_code = temp.position_code

        employees = frappe.get_all("Employee",
            filters={"position_code": position_code},
            fields=["name", "employee_name"]
        )

        invalid_employees = []
        for emp in employees:
            res_forms = frappe.get_all("Resignation Form",
                filters={"employee": emp.name, "docstatus": ["!=", 2]},
                fields=["name"]
            )
            if not res_forms:
                invalid_employees.append(emp.employee_name)
        if invalid_employees:
            frappe.throw(
                f"Cannot assign this Temp Code. Employee(s) {', '.join(invalid_employees)} in Position Code {position_code} do not have a Resignation Form."
            )

        other_emp = frappe.get_all("Employee",
            filters={"temp_code": doc.temp_code, "status": "Active", "name": ["!=", doc.name]},
            fields=["name"]
        )
        if other_emp:
            frappe.throw(f"Temp Code '{doc.temp_code}' is already assigned to another active employee.")

    # 3. Position Code check
    if doc.position_code:
        other_emp = frappe.get_all("Employee",
            filters={"position_code": doc.position_code, "status": "Active", "name": ["!=", doc.name]},
            fields=["name"]
        )
        if other_emp:
            frappe.throw(f"Position Code '{doc.position_code}' is already assigned to another active employee.")

    # 4. Sub Code check
    if doc.sub_code:
        other_emp = frappe.get_all("Employee",
            filters={"sub_code": doc.sub_code, "status": "Active", "name": ["!=", doc.name]},
            fields=["name"]
        )
        if other_emp:
            frappe.throw(f"Sub Code '{doc.sub_code}' is already assigned to another active employee.")



@frappe.whitelist()
def update_employee_no(name,employee_number):
    # to rename the employee number using button
    emp = frappe.get_doc("Employee",name)
    emps=frappe.get_all("Employee",{"status":"Active"},['*'])
    for i in emps:
        if emp.employee_number == employee_number:
            pass
        elif i.employee_number == employee_number:
            frappe.throw(f"Employee Number already exists for {i.name}")
        else:
            frappe.db.set_value("Employee",name,"employee_number",employee_number)
            frappe.rename_doc("Employee", name, employee_number, force=1)
            return employee_number

@frappe.whitelist()
def trigger_email_for_pf_activation(name, employee_name, user_id):
    attachments = [frappe.attach_print("Employee", name, 
        file_name='PF Account Activation', print_format="PF Account Activation")]
    
    frappe.sendmail(
        sender='hr@kblservices.in',
        recipients=[user_id],
        # recipients=['jothi.m@groupteampro.com'],
        subject="PF Account Activation",
        message="""<p style ="font-family: Calibri, sans-serif;">Dear {},</p>
            <p style ="font-family: Calibri, sans-serif;">With reference to your Provident Fund Account, kindly activate your PF account using the attached document and follow the steps mentioned.</p>
            <br>
            <br>
            <br>
            <p style ="font-family: Calibri, sans-serif;">For any further queries, please place a mail for call back.</p>
            <br>
            <br>
            <br><p style ="font-family: Calibri, sans-serif;">Regards,<br>KBL Services Limited</p>""".format(employee_name),
        now=True,
        attachments=attachments
    )
    return "ok"

