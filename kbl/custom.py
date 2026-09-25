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


def update_website_context(context):
    context.update(dict(
        splash_image = '/files/kbl_logo.png'
    ))
    return context

# @frappe.whitelist()
# def create_employee_onboarding(doc,method):
#     # create employee onboarding document when job applicant is present
#     if doc.job_applicant:
#         emp_onboarding = frappe.new_doc('Employee Onboarding')
#         emp_onboarding_template = frappe.get_all('Employee Boarding Activity',{'parent':"HR-EMP-ONT-00003"},['activity_name'])
#         emp_onboarding.update({
#             "job_applicant": doc.job_applicant,
#             "employee_name":doc.employee_name,
#             "employee":doc.name,
#             "boarding_status":"In Process",
#             "job_offer": frappe.get_value("Job Offer",{'job_applicant':doc.job_applicant},['name']),
#             "employee_onboarding_template": "HR-EMP-ONT-00003",
#             "boarding_begins_on":doc.date_of_joining
#         })
#         for activity in emp_onboarding_template:
#             emp_onboarding.append('activities', {
#                 "activity_name": activity.activity_name
#             })
#         emp_onboarding.save(ignore_permissions=True)

# @frappe.whitelist()
# def create_user(doc,method):
# 	frappe.db.set_value('Joining Form',doc.name,'date',today())
# 	frappe.db.set_value('Joining Form',doc.name,'nominated_date',today())
# 	frappe.db.set_value('Job Applicant',doc.name,'date_1',today())
# 	from frappe.utils import random_string
# 	password = random_string(8)
# 	candidate_name = doc.applicant_name
# 	email_id = doc.email_id
# 	phone_number = doc.phone_number
# 	position_applied_for = doc.job_title
# 	user = frappe.new_doc("User")
# 	user.email = email_id
# 	user.first_name = candidate_name
# 	user.send_welcome_email = 0
# 	user.user_type = 'System User'
# 	user.module_profile = 'Job Applicant'
# 	user.role_profile_name = 'Job Applicant'
# 	user.new_password = password
# 	user.save(ignore_permissions=True)
# 	frappe.db.commit()
# 	add_arole(email_id)
# 	# add_user_permission(email_id,doc.name)
# 	send_welcome_mail(email_id,candidate_name,password)
    
@frappe.whitelist()
def add_arole(email):
    role=frappe.db.get_all('Has Role',fields=['*'],filters={'parent':email,'role':'Job Applicant'})
    if not role:
        result= frappe.get_doc({
            "doctype": "Has Role",
            "parent": email,
            "parentfield": "roles",
            "parenttype": "User",
            "role": "Job Applicant"
            }).insert()
    doc = frappe.get_doc('User',email)
    doc.save(ignore_permissions=True)
    frappe.db.commit()

@frappe.whitelist()
def add_user_permission(email,job_applicant):
    # create user for job applicant
    frappe.errprint(job_applicant)
    user_permission = frappe.db.exists('User Permission',{'user':email,'allow':'Job Applicant','for_value':job_applicant})
    if not user_permission:
        result= frappe.get_doc({
            "doctype": "User Permission",
            "user": email,
            "allow": "Job Applicant",
            "for_value": job_applicant,
            "apply_to_all_doctypes": 1
            }).insert()

# @frappe.whitelist()
# def send_welcome_mail(email,candidate_name,password):
# 	template = 'job_applicant_created'
# 	args = {
# 		"site_url":frappe.utils.get_url(),
# 		"full_name":candidate_name,
# 		"email_id":email,
# 		"password":password
# 	}
# 	frappe.sendmail(recipients=[email],
# 		template=template,
# 		args=args,
# 		subject=_('Job Applicant Login Creation'))

    
# @frappe.whitelist()
# def update_user(doc,method):
#     # update role profile to employee on every update in employee
#     if doc.user_id:
#         user = frappe.get_doc('User',doc.user_id)
#         user.role_profile_name = 'Employee'
#         user.username = doc.name
#         user.save(ignore_permissions=True)
#         frappe.db.commit()

# @frappe.whitelist()
# def block_attendance(attendance_date,employee):
#     # to block attendance of a designation in particular date
#     employee_designation = frappe.get_value("Employee",{"name":employee},"designation")
#     blocked_date = frappe.db.get_single_value('Block Attendance', 'block_date')
#     blocked_designation = frappe.db.get_single_value('Block Attendance', 'designation')
#     if employee_designation == blocked_designation and attendance_date == blocked_date:
#         frappe.errprint("blocked")
#         return 'Blocked'

# @frappe.whitelist()
# def att_time_restriction(attendance_date,employee):
#     if frappe.session.user != "nandan.mn@gmail.com" or frappe.session.user != "madhavishanbogh143@gmail.com":
#         from frappe.utils import add_to_date
#         time = nowtime()
#         emp_shift = frappe.db.get_value('Employee',{"name":employee},'shift_type')
#         current_date = datetime.today()
#         attendance_date = datetime.strptime(attendance_date,'%Y-%m-%d')
#         previous_date = current_date + timedelta(days=-1)
#         if attendance_date.date() <= previous_date.date():
#             return 'Previous Day'
#         if emp_shift == 'Night Shift':
#             if datetime.strptime(time,'%H:%M:%S.%f').time()  > datetime.strptime('21:30', '%H:%M').time():

#                 return 'Late Entry'
#         else:  
#             if datetime.strptime(time,'%H:%M:%S.%f').time()  > datetime.strptime('11:30', '%H:%M').time():        
        
#                 return "Late"
            
@frappe.whitelist()
def update_previous_leave_allocation_manually():
    employee = frappe.db.sql(""" select date_of_joining,name from `tabEmployee` where status = 'Active' """,as_dict=True)
    current_date = date.today()
    for i in employee:
        d = add_months(i.date_of_joining,1)
        if d <= current_date:
            print(d)
            print(i.name)
            exist = frappe.db.exists("Leave Allocation",{"leave_type":"Privilege Leave","employee":i.name,"docstatus":1})
            if not exist:
                new_all = frappe.new_doc("Leave Allocation")
                new_all.employee = i.name
                new_all.new_leaves_allocated = 1.5
                new_all.leave_type = "Privilege Leave"
                new_all.company =frappe.db.get_value("Employee",i.name,["company"])
                new_all.from_date = date.today()
                new_all.to_date = date.today().replace(month=12, day=31)
                new_all.save(ignore_permissions=True)
                new_all.submit()
            else:
                priv = frappe.get_doc("Leave Allocation",exist)
                priv.new_leaves_allocated = 1.5
                priv.total_leaves_allocated = priv.total_leaves_allocated + priv.new_leaves_allocated
                priv.save(ignore_permissions=True)




# @frappe.whitelist()
# def create_sick_leave_allocation(doc, method):
#     date_of_joining = doc.date_of_joining    
#     if isinstance(date_of_joining, str):
#         try:
#             year, month, day = map(int, date_of_joining.split('-'))
#         except ValueError:
#             frappe.throw("Date of joining is not in the expected format YYYY-MM-DD")
#     elif isinstance(date_of_joining, datetime.datetime):
#         year, month, day = date_of_joining.year, date_of_joining.month, date_of_joining.day
#     else:
#         frappe.throw("Date of joining is neither a string nor a datetime object")   
#     att_date_obj = datetime.datetime(year, month, day)
#     joining_date = att_date_obj.date()
#     joining_month = att_date_obj.month
#     joining_year = att_date_obj.year + 1
#     to_date = joining_date.replace(year=joining_year) 
#     months_remaining = 12 - joining_month + 1
#     total_leave_days = (months_remaining / 12) * 7
#     total_leave_days = math.ceil(total_leave_days)
#     if not frappe.db.exists("Leave Allocation", {
#         "employee": doc.employee_number,
#         "leave_type": "Sick Leave",
#         "docstatus": 1,
#         "from_date": doc.date_of_joining,
#         "to_date": to_date
#     }):
#         sla = frappe.new_doc("Leave Allocation")
#         sla.employee = doc.employee_number
#         sla.employee_name = doc.first_name
#         sla.leave_type = "Sick Leave"
#         sla.from_date = doc.date_of_joining
#         sla.to_date = to_date
#         sla.total_leaves_allocated = 12
#         sla.new_leaves_allocated = 12
#         sla.insert(ignore_permissions=True)
#         sla.submit()


# @frappe.whitelist()
# def create_privilege_leave_allocation(doc, method):
#     date_of_joining = doc.date_of_joining
#     if isinstance(date_of_joining, str):
#         year, month, day = map(int, date_of_joining.split('-'))
#     elif isinstance(date_of_joining, datetime.datetime):
#         year, month, day = date_of_joining.year, date_of_joining.month, date_of_joining.day
#     # year, month, day = map(int, doc.date_of_joining.split('-'))
#     att_date_obj = datetime.datetime(year, month, day)
#     joining_date=att_date_obj.date() 
#     # joining_date = datetime.strptime(doc.date_of_joining, '%Y-%m-%d')
#     joining_month = att_date_obj.month
#     joining_year = att_date_obj.year + 1
#     to_date = joining_date.replace(year=joining_year)
#     months_remaining = 12 - joining_month + 1
#     total_leave_days = (months_remaining / 12) * 7
#     total_leave_days = math.ceil(total_leave_days)
#     if not frappe.db.exists("Leave Allocation", {
#         "employee": doc.employee_number,
#         "leave_type": "Privilege Leave",
#         "docstatus": 1,
#         "from_date": doc.date_of_joining,
#         "to_date": to_date
#     }):
#         sla = frappe.new_doc("Leave Allocation")
#         sla.employee = doc.employee_number
#         sla.employee_name = doc.first_name
#         sla.leave_type = "Privilege Leave"
#         sla.from_date = doc.date_of_joining
#         sla.to_date = to_date
#         sla.total_leaves_allocated = 18
#         sla.is_carry_forward=1
#         sla.new_leaves_allocated = 18
#         sla.insert(ignore_permissions=True)

#         # Submit the newly created document
#         sla.submit()

@frappe.whitelist()
def before_submit(doc, method):
    # Calculate available leave balance for the employee
    employee = frappe.get_doc("Employee", doc.employee)
    leave_balance = get_leave_balance(employee, doc.leave_type)

    # Check if a medical certificate is provided
    if not doc.get("attache_medical_certificate"):
        # Check if sufficient balance is available
        if leave_balance >= doc.total_leave_days:
            doc.leave_type = "Earned Leave"  # Set leave type to Earned Leave
        else:
            doc.leave_type = "Leave Without Pay"  # Set leave type to Leave Without Pay
    else:
        doc.leave_type = "Sick Leave"  # Set leave type to Sick Leave if medical certificate is provided

    # Check if sick leave is being accrued within the same calendar year
    today = frappe.utils.today()
    leave_year = doc.from_date.year
    if leave_year == today.year:
        doc.sick_leave_accrued = True
    else:
        doc.sick_leave_accrued = False

def get_leave_balance(employee, leave_type):
    # Query leave allocation records for the given employee and leave type
    leave_allocations = frappe.get_all("Leave Allocation",
                                       filters={"employee": employee.name, "leave_type": leave_type},
                                       fields=["total_leaves_allocated", "leaves_taken"])

    # Calculate available leave balance
    total_allocated = sum([allocation.total_leaves_allocated for allocation in leave_allocations])
    total_taken = sum([allocation.leaves_taken for allocation in leave_allocations])
    balance = total_allocated - total_taken

    return balance

# @frappe.whitelist()
# def lead_create(lead):
# 	new_lead = frappe.get_doc("Visit Report",{"name":lead},["*"])
# 	if new_lead.leadcustomer == "Lead":
# 		new_doc = frappe.new_doc('Lead')
# 		new_doc.lead_name = new_lead.person_name  
# 		new_doc.email_id = new_lead.email_address
# 		new_doc.lead_owner = new_lead.lead_owner
# 		new_doc.salutation = new_lead.salutation
# 		new_doc.designation = new_lead.designation
# 		new_doc.gender = new_lead.gender
# 		new_doc.save(ignore_permissions=True)
    
# 	elif new_lead.leadcustomer == "Customer":
# 		doc_new = frappe.new_doc('Customer')
# 		doc_new.customer_name = new_lead.person_name  
# 		doc_new.customer_type = new_lead.type_name
# 		doc_new.customer_group = new_lead.customer_group
# 		doc_new.salutation = new_lead.salutation
# 		doc_new.territory = new_lead.territory_name
# 		doc_new.gender = new_lead.gender
# 		doc_new.save(ignore_permissions=True)
    

# @frappe.whitelist()
# def inactive_employee(doc,method):
# 	if doc.status=="Active":
# 		if doc.relieving_date:
# 			throw(_("Please remove the relieving date for the Active Employee."))


# @frappe.whitelist()
# def visit_report(doc,method):
#     # visit report will be sent as mail to sales manager
#     data = '' 
#     data += 'Dear Sir/Mam,<br>Kindly Check The Below Details For Visit Report <br><table class="table table-bordered" border="1">'
#     data += '<tr><td>Visit Type</td><td>%s</td></tr>' % doc.visit_type
#     data += '<tr><td>Type</td><td>%s</td></tr>' % doc.type
#     data += '<tr><td>Visit To</td><td>%s</td></tr>' % doc.visit_to or doc.leadcustomer
#     data += '<tr><td>Customer/Lead</td><td>%s</td></tr>' % doc.party or doc.person_name
#     data += '<tr><td>Email</td><td>%s</td></tr>' % doc.email_address or doc.email_id
#     data += '<tr><td>Address</td><td>%s</td></tr>' % doc.customer_address or doc.new_address
#     data += '<tr><td>Status</td><td>%s</td></tr>' % doc.status_update
#     data += '<tr><td>Next Action</td><td>%s</td></tr>' % doc.next_action
#     data += '<tr><td>Next Follow Up By</td><td>%s</td></tr>' % doc.follow_up_owner
#     data += '<tr><td>Next Follow Up On</td><td>%s</td></tr>' % doc.date_of_follow_up
#     data += '<tr><td>Remarks</td><td>%s</td></tr>' % doc.remarks
#     data += '<tr><td>Visit Address</td><td>%s</td></tr>' % doc.address
#     data += '</table>'
#     recipient = [email.strip() for email in doc.sales_manager_email.split(',')]

#     frappe.sendmail(
#         recipients=recipient,
#         subject=('Visit Details'),
#         header=('Visit Report'),
#         message=data
#     )


# @frappe.whitelist()
# def visit_report(doc,method):
#     # visits = frappe.get_all("Visit Report", ["*"])

#     data = """
#         <html>
#         <head>
#             <style>
#                 table {
#                     border-collapse: collapse;
#                     width: 100%;
#                 }
#                 th, td {
#                     border: 1px solid black;
#                     padding: 8px;
#                     text-align: left;
#                 }
#             </style>
#         </head>
#         <body>
#             <p>Dear Sir/Mam,</p>
#             <p>Kindly Check The Below Details For Visit Report</p>
#             <table>
#                 <tr>
#                     <th>Visit Type</th>
#                     <th>Type</th>
#                     <th>Visit To</th>
#                     <th>Customer/Lead</th>
#                     <th>Status</th>
#                     <th>Next Action</th>
#                     <th>Next Follow Up By</th>
#                     <th>Next Follow Up On</th>
#                     <th>Remarks</th>
#                     <th>Visit Address</th>
#                 </tr>
#     """

#     # for visit in doc:
#     data += """
#         <tr>
#             <td>{}</td>
#             <td>{}</td>
#             <td>{}</td>
#             <td>{}</td>
#             <td>{}</td>
#             <td>{}</td>
#             <td>{}</td>
#             <td>{}</td>
#             <td>{}</td>
#             <td>{}</td>
#         </tr>
#     """.format(
#         doc.get("visit_type"),
#         doc.get("type"),
#         doc.get("visit_to"),
#         doc.get("party"),
#         doc.get("status_update"),
#         doc.get("next_action"),
#         doc.get("follow_up_owner"),
#         doc.get("date_of_follow_up"),
#         doc.get("remarks"),
#         doc.get("address"),
#     )

#     data += """
#             </table>
#         </body>
#         </html>
#     """

#     frappe.sendmail(
#         recipients=['sahayasterwin17@gmail.com', 'sahayasterwin.a@groupteampro.com'],
#         subject='Visit Details',
#         message=data,
#     )

# @frappe.whitelist()
# def update_employee_no(name,employee_number):
#     # to rename the employee number using button
#     emp = frappe.get_doc("Employee",name)
#     emps=frappe.get_all("Employee",{"status":"Active"},['*'])
#     for i in emps:
#         if emp.employee_number == employee_number:
#             pass
#         elif i.employee_number == employee_number:
#             frappe.throw(f"Employee Number already exists for {i.name}")
#         else:
#             frappe.db.set_value("Employee",name,"employee_number",employee_number)
#             frappe.rename_doc("Employee", name, employee_number, force=1)
#             return employee_number


# @frappe.whitelist()
# def crm_att(doc,method):
#     # for sales person crm attendance will be created
#     if doc.sales_person == 1:
#         new_doc = frappe.new_doc('CRM Attendance')
#         new_doc.employee = doc.employee  
#         new_doc.emp_name = doc.employee_name
#         new_doc.company = doc.company
#         new_doc.date = doc.attendance_date
#         new_doc.department = doc.department
#         new_doc.status = doc.status
#         new_doc.attendance = doc.name
#         new_doc.save(ignore_permissions=True)

from frappe.utils import now_datetime
from hrms.hr.doctype.leave_allocation.leave_allocation import OverlapError

def check_overlap(leave_allocation, check_date):
    # Your implementation here
    pass


# @frappe.whitelist()
# def create_privilege_leave():
#     # Fetch all active employees
#     employees = frappe.get_all("Employee", {"status": "Active"}, ["*"])
#     current_date = datetime.now().date()
#     last_day_of_month = datetime(current_date.year, current_date.month, calendar.monthrange(current_date.year, current_date.month)[1]).date()

#     for emp in employees:
#         doj = emp.date_of_joining

#         existing_allocations = frappe.get_all(
#             "Leave Allocation",
#             filters={
#                 "employee": emp.name,
#                 "leave_type": "Privilege Leave",
#                 "to_date": "31-12-2024",
#                 "docstatus": 1,  # Submitted documents
#             },
#             fields=["name", "new_leaves_allocated"]
#         )

#         if existing_allocations:
#             for allocation in existing_allocations:
#                 try:
#                     allocation_doc = frappe.get_doc("Leave Allocation", allocation["name"])
#                     allocation_doc.new_leaves_allocated += 1.5
#                     allocation_doc.save(ignore_permissions=True)
#                     allocation_doc.submit()
#                 except OverlapError as e:
#                     # Log the error and continue to the next iteration
#                     frappe.log_error(f"OverlapError: {e}", "create_privilege_leave")
#                     continue
#                 except Exception as e:
#                     # Re-raise the exception if it's not an OverlapError
#                     raise
#         else:
#             # Create a new "Privilege Leave" allocation if not exists
#             la = frappe.new_doc("Leave Allocation")
#             la.employee = emp.name
#             la.leave_type = "Privilege Leave"
#             la.new_leaves_allocated = 1.5
#             la.from_date = doj
#             la.to_date = last_day_of_month

#             try:
#                 la.save(ignore_permissions=True)
#                 la.submit()
#                 print('New Leave Allocation created successfully')
#             except OverlapError as e:
#                 # Log the error and continue to the next iteration
#                 frappe.log_error(f"OverlapError: {e}", "create_privilege_leave")
#                 continue
#             except Exception as e:
#                 # Re-raise the exception if it's not an OverlapError
#                 raise

from datetime import datetime, time
@frappe.whitelist()
def validate_block_att(doc,method):
    # attendance restrictions based on shift timings
    if doc.is_new():
        from datetime import datetime, timedelta
        frappe.errprint("Hello1")
        employee = doc.employee
        attendance_date = doc.attendance_date
        emp_id = doc.employee
        frappe.errprint(emp_id)
        emp = frappe.get_doc("Employee", emp_id)
        shift_type = frappe.db.get_value("Employee", {'name': emp_id}, ['shift_type'])
        etime = frappe.db.get_value("Shift Type", {"name": shift_type}, ['checkin_end_time'])
        ltime_str = frappe.db.get_value("Shift Type", {"name": shift_type}, ['checkin_late'])

        if ltime_str:
            if isinstance(ltime_str, timedelta):
                frappe.errprint("if1")
                ltime_time = (datetime.min + ltime_str).time()
            else:
                frappe.errprint("else1")
                ltime_time = datetime.strptime(ltime_str, '%H:%M:%S').time()

        if etime:
            if isinstance(etime, timedelta):
                frappe.errprint("if2")
                etime_time = (datetime.min + etime).time()
            else:
                frappe.errprint("else2")
                etime_time = datetime.strptime(etime, '%H:%M:%S').time()

        # if isinstance(attendance_date, datetime.date):
        #     attendance_date_str = attendance_date.strftime('%Y-%m-%d')
        # elif isinstance(attendance_date, str):
        #     attendance_date_str = attendance_date

        # attendance_date_obj = datetime.strptime(attendance_date, '%Y-%m-%d')

        # formatted_date = attendance_date_obj.strftime('%d-%m-%Y')
        if isinstance(attendance_date, str):
            attendance_date = datetime.strptime(attendance_date, '%Y-%m-%d').date()
        current_date = datetime.today().date()
        current_time = datetime.now().time()
        restriction=frappe.db.get_value("Employee", {'user_id': frappe.session.user}, ['no_restrictions'])
        if restriction == 0:
            if shift_type:
                if attendance_date == current_date and current_time > ltime_time:
                    frappe.throw('Attendance cannot be marked one and half hour after the shift start timing')
                elif attendance_date < current_date:
                    frappe.throw('Attendance cannot be marked for past dates')
                elif attendance_date == current_date and etime_time <= current_time <= ltime_time:
                    Late = 1
                    doc.late_entry=Late	
                    doc.save()
                    frappe.msgprint('Attendance marked one hour after shift start timing will be marked as Late.')
            else:
                if emp.designation != 'Data Entry Operator':
                    if attendance_date == datetime.today().date():
                        if time(10, 30) <= datetime.now().time() <= time(11, 59):
                            Late = 1
                            doc.late_entry=Late	
                            doc.save()
                            frappe.msgprint('Attendance marked between 10.30AM and 11:59AM will be marked as Late.')	
                        elif datetime.now().time() > time(18, 59):
                            frappe.throw('Attendance cannot be marked after 11:59AM.')
                    elif attendance_date() < datetime.today().date():
                        frappe.throw('Attendance cannot be marked for past dates.')
        # else:
        #     frappe.errprint("else part")
            
@frappe.whitelist
def att_restriction():
    shift_time=frappe.db.get_value("Shift Type",{"checkin_start_time"('<=',nowdate)},["name"])


# @frappe.whitelist()
# def contract_end_mail():
#     # reminder for contract end will be sent from 30 days prior
#     start_date = nowdate()
#     end_date = add_days(nowdate(), 30)
#     count = 0
#     hr_users = frappe.get_all("User", {"role": ('in', ["HR User", "HR Manager"]), "enabled": 1}, ["email"])
#     hr_user_emails = [user["email"] for user in hr_users]  
#     data = ""
#     data += '<table border="1" width="100%" style="border-collapse: collapse;text-align: center;" ><tr style="background-color: #be83d4;color:white;"><b><td width="5%">S.NO</td><td width="10%">EMP ID</td><td width="20%">EMPLOYEE NAME</td><td width="20%">DEPARTMENT</td><td width="20%">DESIGNATION</td><td width="20%">CONTRACT END DATE</td><td width="5%">DAYS LEFT</td></b></tr>'
    
#     exp_employees = frappe.db.sql("""
#         SELECT name, employee_name, designation, department, contract_end_date 
#         FROM `tabEmployee` 
#         WHERE contract_end_date BETWEEN %s AND %s
#         AND status = 'Active'                     
#     """, (start_date, end_date), as_dict=True)
    
#     hod_mail = []
    
#     for emp in exp_employees:
#         count += 1
#         hod = frappe.db.get_value("Employee", {"name": emp.name}, "reports_to")
#         hod_email = frappe.db.get_value("Employee", {"name": hod}, "user_id")
#         if hod_email:
#             hod_mail.append(hod_email)
#         remaining_days = date_diff(emp.contract_end_date, start_date)
#         data += '<tr><td>%s</td><td style="text-align: left;">%s</td><td style="text-align: left;">%s</td><td style="text-align: left;">%s</td><td style="text-align: left;">%s</td><td style="text-align: left;">%s</td><td>%s</td></tr>' % (count, emp.name, emp.employee_name, emp.designation, emp.department, emp.contract_end_date or ' ', remaining_days)
    
#     data += '</table>'
    
#     frappe.sendmail(
#         recipients=['hrops@kblservices.in'],
#         # cc=hod_mail,  
#         subject='Contract End Details - {}'.format(nowdate()),
#         message="""
#             <p style ="font-family: Calibri, sans-serif;">Dear Sir/Madam,<br>
#             Please find the below list of employees due for contract renewal:<br>
#             {} <br>
#             Thanks & Regards,<br>
#             HR Department,<br>
#             KBL Services Ltd, Bengaluru<br>
#             *This email has been automatically generated. Please do not reply*</p>
#         """.format(data)
#     )




# @frappe.whitelist()
# def update_relieving_date(date,employee,posting_date):
#     frappe.db.set_value("Employee",employee,"relieving_date",date)
#     frappe.db.set_value("Employee",employee,"exit_type","Resigned")
#     frappe.db.set_value("Employee",employee,"resignation_letter_date",posting_date)


@frappe.whitelist()
def email_communication(designation,template,content,region):
    # email communication based on designation choosed
    names = []
    try:
        data = json.loads(designation)
    except json.JSONDecodeError:
        frappe.log_error("Invalid JSON format for 'designation'")
        return ""
    for item in data:
        if not isinstance(item, dict) or 'designation' not in item:
            frappe.log_error("Invalid data format for 'designation'")
            continue
        designation_value = item['designation']
        employees = frappe.get_all("Employee", filters={"status": "Active", "designation": designation_value}, fields=["user_id"])        # Append employee names to 'names' list
        for employee in employees:
            names.append(employee.user_id)
    emailid= names
    
    frappe.sendmail(
        recipients=emailid,
        cc=['hrops@kblservices.in '],
        subject=template,
        message="""
           <p style ="font-family: Calibri, sans-serif;"><b> Dear Sir/Mam,<b><b>{}
           Thanks & Regards,<br>
                    HR Department,<br>
                    KBL Services Ltd, Bengaluru<br>
                    *This email has been automatically generated. Please do not reply*</p>
                """.format(content)
    )
    region_employee(region,template,content)

import json
@frappe.whitelist()
def region_employee(region,template,content):
    # email communication based on region choosed
    names = []
    try:
        data = json.loads(region)
    except json.JSONDecodeError:
        frappe.log_error("Invalid JSON format for 'region'")
        return ""
    for item in data:
        if not isinstance(item, dict) or 'region' not in item:
            frappe.log_error("Invalid data format for 'region'")
            continue
        designation_value = item['region']
        employees = frappe.get_all("Employee", filters={"status": "Active", "region": designation_value}, fields=["user_id"])        # Append employee names to 'names' list
        for employee in employees:
            names.append(employee.user_id)
    emailid= names
    
    frappe.sendmail(
        recipients=emailid,
        cc='',
        subject=template,
        message="""
           <p style ="font-family: Calibri, sans-serif;"><b> Dear Sir/Mam,<b><b>{}
           Thanks & Regards,<br>
                    HR Department,<br>
                    KBL Services Ltd, Bengaluru<br>
                    *This email has been automatically generated. Please do not reply*</p>
                """.format(content)
    )

@frappe.whitelist()
def new_occurrence_count(type,emp):
    # while creating new warning, the count will be updated based on the previous documents
    if frappe.db.exists("Warning Letter", {"employee":emp,"issue_type":type}):
        count = frappe.db.sql("""SELECT count(*) as count FROM `tabWarning Letter` WHERE employee = %s AND issue_type=%s ORDER BY creation DESC LIMIT 1""",(emp,type), as_dict=True)
        frappe.errprint(count[0]['count'])
        count = count[0]['count'] + 1
    else:
        count = 1
    return count


# @frappe.whitelist()
# def contract_end_reminder():
#     # mail regarding contract renewal
#     start_date = nowdate()
#     end_date = add_days(nowdate(),30)
#     exp_employees = frappe.db.sql("""
#     SELECT name, employee_name, designation, department, contract_end_date
#     FROM `tabEmployee`
#     WHERE contract_end_date BETWEEN %s AND %s
#     AND status = 'Active'
# """, (start_date, end_date), as_dict=True)

#     for emp in exp_employees: 
#         hod = frappe.db.get_value("Employee", {"name": emp.name}, ["reports_to"])
#         # hod_mail = frappe.db.get_value("Employee", {"name": hod}, ["user_id"]) if hod else None
#         emp_mail = frappe.db.get_value("Employee", {"name": emp.name}, ["user_id"])
#         hod_name = frappe.db.get_value("Employee", {"name": hod}, ["employee_name"]) 
#         # print (hod)
#         frappe.sendmail(
#                 recipients=emp_mail,
#                 # cc=hod_mail if hod_mail else [],  
#                 cc=['hrops@kblservices.in'],
#                 subject='Consent for Renewal of Job Contract  - {}'.format(nowdate()),
#                 message="""
#                     <p style ="font-family: Calibri, sans-serif;">Dear Sir/Madam,<br> <br> 
#                     We are pleased to inform you that we are extending an offer to renew your job contract with KBL Services Ltd, for a period of one year.<br>
#                     We are confident that your continued presence within our organization will further contribute to our success. Therefore, we are offering you a one-year extension of your job contract. <br>
#                     By signing this letter, you acknowledge your agreement to the terms and conditions outlined in your previous Offer letter shared by us. <br>
#                     Please review the attached contract carefully, sign where indicated, and return it to the Human Resources Department to finalize the renewal process. <br>
#                     Should you have any questions or require further clarification regarding your renewed contract, please do not hesitate to contact the Human Resources Department. <br> 
#                     We look forward to your continued contributions to KBL Services Ltd and to a mutually beneficial working relationship over the coming year. <br>
#                     Thank you for your dedication and commitment. <br> <br><br>  
#                     Sincerely, <br> 
#                     Chandramouli Bharadwaj <br> 
#                     Chief Executive Officer <br><br> 

#                     I, {} hereby acknowledge my consent to the renewal of my job contract with KBL Services Ltd for a period of one year, effective from_________________. <br> <br><br>
#                     [Employee Signature]<br> 
#                     Date: {} <br><br>
#                     I,{}, hereby acknowledge my consent to the renewal of my  reportee Mr/Ms. {} job contract with KBL Services Ltd for a period of one year, effective from ____________________. <br> <br> <br> 
#                     [Employer Signature]  <br> 
#                     Date: {} 



#                     Thanks & Regards,<br>
#                     HR Department,<br>
#                     KBL Services Ltd, Bengaluru<br>
#                     *This email has been automatically generated. Please do not reply*</p>
#                 """.format(emp.employee_name,nowdate(),hod_name,emp.employee_name,nowdate())
#             )


# @frappe.whitelist()
# def contract_renewal():
#     # mail regarding continuation of service
#     start_date = nowdate()
#     end_date = add_days(nowdate(),30)
#     exp_employees = frappe.db.sql("""
#         SELECT name, employee_name, designation, department, contract_end_date, renewal_date,date_of_joining
#         FROM `tabEmployee` 
#         WHERE contract_end_date BETWEEN %s AND %s
#         AND status = 'Active'
#     """, (start_date, end_date), as_dict=True)
#     for emp in exp_employees: 
#         # hod = frappe.db.get_value("Employee", {"name": emp.name}, ["reports_to"])
#         # hod_mail = frappe.db.get_value("Employee", {"name": hod}, ["user_id"]) if hod else None
#         emp_mail = frappe.db.get_value("Employee", {"name": emp.name}, ["user_id"])
#         # hod_name = frappe.db.get_value("Employee", {"name": hod}, ["employee_name"]) 
#         # print (hod)
#         frappe.sendmail(
#                 recipients=emp_mail,
#                 # cc=hod_mail if hod_mail else [], 
#                 cc=['hrops@kblservices.in'],
#                 subject='Continuation Of the Service',
#                 message="""
#                     <p style ="font-family: Calibri, sans-serif;"><b>Dear Sir/Madam,</b><br><br>
#                     Mr/Ms <u><b>{}</b></u><br>
#                     Emp.ID: <u><b>{}</b></u><br>
#                     Designation:  <u><b>{}</b></u><br>
#                     Present HQ: <b>KBL-Branch</b> <br><br>
#                     Sir, <br><br>
#                     Sub: Continuation of the Service in the company<br>
#                     Ref: Your Appointment letter dated {}<br><br>
#                     With reference to the above, your service in the company is continued as per your request, for a further period of one year on contract basis from <b>{}</b>. <br>
#                     There is no change in the location of deputation, as mentioned in your appointment letter. However, you are transferable as per the requirement of the company. In case no communication is issued by us regarding continuation the contract will end on {}<br> 
#                     All the other terms and conditions of the appointment letter referred above remain unaltered. <br>
#                     Wish you all the best!! <br><br>
#                     Regards , <br> 
#                     Chandramouli Bharadwaj <br> 
#                     Chief Executive Officer <br><br> 


#                     Thanks & Regards,<br>
#                     HR Department,<br>
#                     KBL Services Ltd, Bengaluru<br>
#                     *This email has been automatically generated. Please do not reply*</p>
#                 """.format(emp.employee_name,emp.name,emp.designation,emp.date_of_joining,emp.renewal_date,emp.contract_end_date)
#             )




# @frappe.whitelist()
# def get_monthly_points(doc):
#     # method to create table with the previous month and current month points
#     pips=frappe.db.get_all("Performance Improvement Plan",{'employee':doc.employee,'docstatus':['!=',2]},['*'],order_by='creation DESC', page_length = 3)
#     data = '<table border=1>'
#     months = []
#     points = []
    
#     for p in pips:
#         month = frappe.utils.get_datetime(p.month).strftime("%B-%y")
#         months.append(month)
#         points.append(str(p.achieved_points))
#     data += '<tr>'
#     for month in months:
#         data += f'<td style="background-color:#808080"><b>{month}</b></td>'
#     data += '</tr>'
#     data += '<tr>'
#     for point in points:
#         data += f'<td>{point}</td>'
#     data += '</tr>'
    
#     data += '</table>'
#     return data


# @frappe.whitelist()
# def get_count(doc):
#     # method to count pip documents
#     count=frappe.db.count("Performance Improvement Plan",{'employee':doc.employee})
#     # count = frappe.db.count("Performance Improvement Plan", {'employee': doc.get('employee')})

#     return count


# import datetime
# import calendar
# @frappe.whitelist()
# def get_date(doc):
#     # method to split the date for pip mail
#     date_str = frappe.db.sql("""SELECT month FROM `tabPerformance Improvement Plan` WHERE employee = %s ORDER BY month DESC LIMIT 1""", (doc.employee,), as_dict=True)

#     date = date_str[0]['month']
#     month = date.month + 1
#     year = date.year
#     if month == 13:
#         month = 1
#         year += 1
#     last_day = calendar.monthrange(year, month)[-1]
#     new_date = str(last_day) + '-' + str(month) +'-'+str(year)
#     # new_date = datetime.datetime(year, month, last_day)
#     return new_date

@frappe.whitelist()
def pip_mail(name,employee,branch_manager_mail_id,emp_name,cc1,cc2,cc3):
    # method that triggers the pip mail
    date = today()
    print(date)
    cc=''
    cc_1=''
    cc_2=''
    cc_3=''
    if cc1 is not None:
        cc_1=cc1
    if cc2 is not None:
        cc_2=cc2
    if cc3 is not None:
        cc_3=cc3
    if branch_manager_mail_id is not None:
        cc=branch_manager_mail_id
    user_id = frappe.get_value('Employee',{ "name":employee},['user_id'])
    frappe.sendmail(
        recipients=[user_id],
        cc = [cc,cc_1,cc_2,cc_3],
        subject="PIP Letter",
        message="""<p style ="font-family: Calibri, sans-serif;">Dear {},</p>
            <p style ="font-family: Calibri, sans-serif;">Kindly find the attached document of PIP Letter for your reference
            </p><br><br>
            <p>Kindly go through the letter to know your performance target for this month.</p><br><br>
            <p> For any assistance kindly contact your Business Manager/HR Department.</p><br><br>
            <p style ="font-family: Calibri, sans-serif;"><br> Thanks&Regards, <br> HR Department, <br> KBL Service Limited, Bengaluru <br> *This email has been automatically generated. Please do not reply*</p>""".format(emp_name),
        now=True,
        attachments=[frappe.attach_print("Performance Improvement Plan", name,
            file_name=name, print_format="PIP Letter")]
    )




# @frappe.whitelist()
# def sal_structure(doc,method):
#     # update the salary structure in employee while submitting assignment
#     # employees = frappe.get_all("Employee", {'status': 'Active'}, ["*"])
#     # for employee in employees:
#     #     # print(employee.name)
#     #     salary_structure_assignment = frappe.db.sql("""
#     #         SELECT name,salary_structure
#     #         FROM `tabSalary Structure Assignment`
#     #         WHERE docstatus = 1 AND employee = %s 
#     #         ORDER BY from_date DESC
#     #         LIMIT 1
#     #     """ % frappe.db.escape(employee.name), as_dict=True)
        
#     #     if salary_structure_assignment:
#     #         ss_name = salary_structure_assignment[0]['salary_structure']
#     #         print(ss_name)
#     frappe.db.set_value("Employee", doc.employee, 'salary_structure', doc.salary_structure)


@frappe.whitelist()
def attendance_correction():
    checkin = frappe.db.sql("""update `tabJob Applicant` set docstatus = 0 where name  = "AB - renishasiva14@gmail.com - customer-suuport-associate" """,as_dict = True)

# @frappe.whitelist()
# def applicant_creation(doc,method):
#     # mail sent to applicant as acknowledgement once it is created in ERP
#     candidate=doc.email_id
#     cname=doc.applicant_name
#     frappe.sendmail(
#         recipients=candidate,
#         cc='',  
#         subject='Job Application Received',
#         message="""
#             <p style ="font-family: Calibri, sans-serif;">Dear {},<br>
#             Thank You for Applying. We received your job application, it is currently under review.<br><br>
#             Thanks & Regards,<br>
#             HR Department,<br>
#             KBL Services Ltd, Bengaluru<br><br>
#             <b>*This email has been automatically generated. Please do not reply*</b></p>
#         """.format(cname)
#     )


@frappe.whitelist()
def warning_letter_mail(name,user_id, issue_type, dep_id=None,branch_mail_id = None):
    # warning letter attachment will be sent to employee when it is approved 
    frappe.errprint(dep_id)
    frappe.sendmail(
        recipients=user_id,
        cc=[dep_id,branch_mail_id],
        subject="Warning Letter",
        # subject= issue_type,
        message="""<p style ="font-family: Calibri, sans-serif;">Dear Sir/Madam,</p>
            <p style ="font-family: Calibri, sans-serif;">Kindly find the attached document of Warning Letter for your reference
            </p><br><p style ="font-family: Calibri, sans-serif;"> Regards, <br> HR Department<br>KBL Services Ltd, Bengaluru</p>""",
        now=True,
        attachments=[frappe.attach_print("Warning Letter", name,
            file_name=name, print_format="Warning Letter")]
    )
    return "Email Successfully Sent"
    


# @frappe.whitelist()
# def job_opening_rename(doc,method):
#     # job opening will be renamed as same as it's job title after it is created
#     frappe.rename_doc("Job Opening",doc.name,doc.job_title,force=1)

@frappe.whitelist()
def compoff_restriction(doc,method):
    # restriction to avoid applying the comp off after 90 days from it's acual date
    if doc.leave_type=="Compensatory Leave":
        alloc = frappe.db.sql("""
            SELECT to_date,name 
            FROM `tabLeave Allocation` 
            WHERE employee = %s 
            AND leave_type="Compensatory Leave"
            AND %s BETWEEN from_date AND to_date 
            AND %s BETWEEN from_date AND to_date
        """, (doc.employee, doc.from_date, doc.to_date), as_dict=True)
        if alloc:
            to_date = alloc[0]['to_date']
            diff = date_diff(doc.posting_date,to_date)
            if diff > 90:
                frappe.throw(_('Compensatory Leave should be taken within the 90 days from the allocation period'))

from datetime import datetime
# @frappe.whitelist()
# def create_privilege_and_sick_leave_1():
#     # sick leave and privilege leaves will be allocated every month on the same date when the employee joined
#     current_date = date.today()
#     emp = frappe.db.sql("""
#         SELECT name,employee_name
#         FROM `tabEmployee` 
#         WHERE 
#             DAY(date_of_joining) = %(day)s 
#             AND status = 'Active'
#     """, {
#         'day': current_date.day,
#         'month': current_date.month
#     })
#     # emp = frappe.db.sql("""
#     #     SELECT name,employee_name
#     #     FROM `tabEmployee` 
#     #     WHERE 
#     #         name ='KSL1739'
#     # """)
#     joining_year = current_date.year +1
#     to_date = current_date.replace(year=joining_year)
#     for e in emp:
#         # check for PL allocation to add with existing
#         # print(e[0])
#         # if e[0] =='KSL0527':
#             # print(e[0])
#         if frappe.db.exists("Leave Allocation", {"employee": e[0],"leave_type": "Privilege Leave","to_date": ('<=',to_date),"docstatus": 1}):
#             latest_document = frappe.get_all(
#                 "Leave Allocation",
#                 filters={
#                     "employee": e[0],
#                     "leave_type": "Privilege Leave",
#                     "to_date": ("<=", to_date),
#                     "docstatus": 1,
#                 },
#                 order_by="to_date desc",
#                 limit_page_length=1
#             )
#             la = frappe.get_doc("Leave Allocation",{'name':latest_document[0].name})
#             if la.new_leaves_allocated < 18:
#                 allocated_leave  = la.new_leaves_allocated + 1.5
#                 allocated_leave_balance = 0
#                 if allocated_leave > 18:
#                     allocated_leave_balance  = 18 - la.new_leaves_allocated
#                 if allocated_leave_balance > 0:
#                     allocated_leave = la.new_leaves_allocated + allocated_leave_balance
#                 else:
#                     allocated_leave_balance = 1.5
#                 la.new_leaves_allocated += allocated_leave_balance
#                 la.total_leaves_allocated += allocated_leave_balance
#                 la.save(ignore_permissions=True)
#                 la.submit()   
#         # new document created when allocation does not exists
#         else:
#             la = frappe.new_doc("Leave Allocation")
#             la.employee = e[0]
#             la.leave_type = "Privilege Leave"
#             la.new_leaves_allocated = 1.5
#             la.from_date = current_date
#             la.to_date = to_date
#             la.carry_forward=1
#             la.save(ignore_permissions=True)
#             la.submit()
#         # check for SL allocation to add with existing
#         if frappe.db.exists("Leave Allocation", {"employee": e[0],"leave_type": "Sick Leave","to_date": ('<=',to_date),"docstatus": 1}):
#             print("Test")
#             print(to_date)
#             latest_document = frappe.get_all(
#                 "Leave Allocation",
#                 filters={
#                     "employee": e[0],
#                     "leave_type": "Sick Leave",
#                     "to_date": ("<=", to_date),
#                     "docstatus": 1,
#                 },
#                 order_by="to_date desc",
#                 limit_page_length=1
#             )
#             la = frappe.get_doc("Leave Allocation",{'name':latest_document[0].name})
#             if la.new_leaves_allocated < 7:
#                 allocated_leave_balance = 0
#                 allocated_leave  = la.new_leaves_allocated + 1
#                 if allocated_leave > 7:
#                     allocated_leave_balance  = 7 - la.new_leaves_allocated
#                 if allocated_leave_balance > 0:
#                     allocated_leave_balance = allocated_leave_balance
#                 else:
#                     allocated_leave_balance = 1
#                 la.new_leaves_allocated += allocated_leave_balance
#                 la.total_leaves_allocated += allocated_leave_balance
#                 la.save(ignore_permissions=True)
#                 la.submit()   
#         # new document created when allocation does not exists
#         else:
#             la = frappe.new_doc("Leave Allocation")
#             la.employee = e[0]
#             la.leave_type = "Sick Leave"
#             la.new_leaves_allocated = 1
#             la.from_date = current_date
#             la.to_date = to_date
#             la.save(ignore_permissions=True)
#             la.submit()

 
# import frappe
# import calendar
# from datetime import date

# @frappe.whitelist()
# def create_privilege_and_sick_leave_1():
#     current_date = date.today()
#     day = current_date.day
#     month = current_date.month
#     last_day = calendar.monthrange(current_date.year, month)[1]

#     if day == last_day:
#         emp = frappe.db.sql("""
#             SELECT name, employee_name, date_of_joining, custom_max_pl_allowed
#             FROM `tabEmployee` 
#             WHERE 
#                 DAY(date_of_joining) = DAY(LAST_DAY(date_of_joining))
#                 AND status = 'Active'
#         """)
#     else:
#         emp = frappe.db.sql("""
#             SELECT name, employee_name, date_of_joining, custom_max_pl_allowed
#             FROM `tabEmployee` 
#             WHERE 
#                 DAY(date_of_joining) = %(day)s 
#                 AND status = 'Active'
#         """, {'day': day})
#     # if day == last_day:
#     #     emp = frappe.db.sql("""
#     #         SELECT name, employee_name, date_of_joining, custom_max_pl_allowed
#     #         FROM `tabEmployee` 
#     #         WHERE 
#     #             name = '65478'
#     #             AND status = 'Active'
#     #     """)
#     # else:
#     #     emp = frappe.db.sql("""
#     #         SELECT name, employee_name, date_of_joining, custom_max_pl_allowed
#     #         FROM `tabEmployee` 
#     #         WHERE 
#     #             name = '65478'
#     #             AND status = 'Active'
#     #     """)

#     for e in emp:
#         employee = e[0]
#         from_date = e[2]
#         custom_max_pl_allowed = e[3]
#         print(employee)
#         # ✅ NEW LOGIC (31 March)
#         # Financial Year Logic (April → March)
#         if current_date.month >= 4:
#             from_date = date(current_date.year, 4, 1)
#             to_date = date(current_date.year + 1, 3, 31)
#         else:
#             from_date = date(current_date.year - 1, 4, 1)
#             to_date = date(current_date.year, 3, 31)
#         print(from_date)
#         print(to_date)
#         # ================= PL =================
#         if frappe.db.exists("Leave Allocation", {
#             "employee": employee,
#             "leave_type": "Privilege Leave",
#             "to_date": ('<=', to_date),
#             "docstatus": 1
#         }):
#             latest_document = frappe.get_all(
#                 "Leave Allocation",
#                 filters={
#                     "employee": employee,
#                     "leave_type": "Privilege Leave",
#                     "to_date": ("<=", to_date),
#                     "docstatus": 1,
#                 },
#                 order_by="to_date desc",
#                 limit_page_length=1
#             )
#             la = frappe.get_doc("Leave Allocation", latest_document[0].name)

#             if custom_max_pl_allowed == 1:
#                 allocated_leave_balance = 1.5
#             else:
#                 if la.new_leaves_allocated < 18:
#                     allocated_leave_balance = min(1.5, 18 - la.new_leaves_allocated)
#                 else:
#                     allocated_leave_balance = 0

#             if allocated_leave_balance > 0:
#                 la.new_leaves_allocated += allocated_leave_balance
#                 la.total_leaves_allocated += allocated_leave_balance
#                 la.save(ignore_permissions=True)

#         else:
#             la = frappe.new_doc("Leave Allocation")
#             la.employee = employee
#             la.leave_type = "Privilege Leave"
#             la.new_leaves_allocated = 1.5
#             la.from_date = current_date
#             la.to_date = to_date
#             la.carry_forward = 1
#             la.save(ignore_permissions=True)
#             la.submit()

#         # ================= SL =================
#         if frappe.db.exists("Leave Allocation", {
#             "employee": employee,
#             "leave_type": "Sick Leave",
#             "to_date": ('<=', to_date),
#             "docstatus": 1
#         }):
#             latest_document = frappe.get_all(
#                 "Leave Allocation",
#                 filters={
#                     "employee": employee,
#                     "leave_type": "Sick Leave",
#                     "to_date": ("<=", to_date),
#                     "docstatus": 1,
#                 },
#                 order_by="to_date desc",
#                 limit_page_length=1
#             )
#             la = frappe.get_doc("Leave Allocation", latest_document[0].name)

#             if la.new_leaves_allocated < 7:
#                 allocated_leave_balance = min(1, 7 - la.new_leaves_allocated)
#                 la.new_leaves_allocated += allocated_leave_balance
#                 la.total_leaves_allocated += allocated_leave_balance
#                 la.save(ignore_permissions=True)

#         else:
#             la = frappe.new_doc("Leave Allocation")
#             la.employee = employee
#             la.leave_type = "Sick Leave"
#             la.new_leaves_allocated = 1
#             la.from_date = current_date
#             la.to_date = to_date
#             la.save(ignore_permissions=True)
#             la.submit()

# @frappe.whitelist()
# def create_privilege_and_sick_leave_1():
#     current_date = date.today()
#     day = current_date.day
#     month = current_date.month
#     last_day = calendar.monthrange(current_date.year, month)[1]
#     if day == last_day:
#         emp = frappe.db.sql("""
#             SELECT name, employee_name, date_of_joining, custom_max_pl_allowed
#             FROM `tabEmployee` 
#             WHERE 
#                 DAY(date_of_joining) = DAY(LAST_DAY(date_of_joining))
#                 AND status = 'Active'
#         """)
#     else:
#         emp = frappe.db.sql("""
#             SELECT name, employee_name, date_of_joining, custom_max_pl_allowed
#             FROM `tabEmployee` 
#             WHERE 
#                 DAY(date_of_joining) = %(day)s 
#                 AND status = 'Active'
#         """, {
#             'day': day
#         })
#     joining_year = current_date.year + 1
#     to_date = current_date.replace(year=joining_year)
#     for e in emp:
#         employee = e[0]
#         custom_max_pl_allowed =e[3]

#         if frappe.db.exists("Leave Allocation", {
#             "employee": employee,
#             "leave_type": "Privilege Leave",
#             "to_date": ('<=', to_date),
#             "docstatus": 1
#         }):
#             latest_document = frappe.get_all(
#                 "Leave Allocation",
#                 filters={
#                     "employee": employee,
#                     "leave_type": "Privilege Leave",
#                     "to_date": ("<=", to_date),
#                     "docstatus": 1,
#                 },
#                 order_by="to_date desc",
#                 limit_page_length=1
#             )
#             la = frappe.get_doc("Leave Allocation", latest_document[0].name)

#             if custom_max_pl_allowed == 1:
#                 allocated_leave_balance = 1.5
#             else:
#                 if la.new_leaves_allocated < 18:
#                     allocated_leave_balance = min(1.5, 18 - la.new_leaves_allocated)
#                 else:
#                     allocated_leave_balance = 0
#             if allocated_leave_balance > 0:
#                 la.new_leaves_allocated += allocated_leave_balance
#                 la.total_leaves_allocated += allocated_leave_balance
#                 la.save(ignore_permissions=True)
            
#             # if la.new_leaves_allocated < 18:
#             #     allocated_leave_balance = min(1.5, 18 - la.new_leaves_allocated)
#             #     la.new_leaves_allocated += allocated_leave_balance
#             #     la.total_leaves_allocated += allocated_leave_balance
#             #     la.save(ignore_permissions=True)
#             #     la.submit()
#         else:
#             la = frappe.new_doc("Leave Allocation")
#             la.employee = employee
#             la.leave_type = "Privilege Leave"
#             la.new_leaves_allocated = 1.5
#             la.from_date = current_date
#             la.to_date = to_date
#             la.carry_forward = 1
#             la.save(ignore_permissions=True)
#             la.submit()

#         if frappe.db.exists("Leave Allocation", {
#             "employee": employee,
#             "leave_type": "Sick Leave",
#             "to_date": ('<=', to_date),
#             "docstatus": 1
#         }):
#             latest_document = frappe.get_all(
#                 "Leave Allocation",
#                 filters={
#                     "employee": employee,
#                     "leave_type": "Sick Leave",
#                     "to_date": ("<=", to_date),
#                     "docstatus": 1,
#                 },
#                 order_by="to_date desc",
#                 limit_page_length=1
#             )
#             la = frappe.get_doc("Leave Allocation", latest_document[0].name)

#             if la.new_leaves_allocated < 7:
#                 allocated_leave_balance = min(1, 7 - la.new_leaves_allocated)
#                 la.new_leaves_allocated += allocated_leave_balance
#                 la.total_leaves_allocated += allocated_leave_balance
#                 la.save(ignore_permissions=True)
#                 la.submit()
#         else:
#             la = frappe.new_doc("Leave Allocation")
#             la.employee = employee
#             la.leave_type = "Sick Leave"
#             la.new_leaves_allocated = 1
#             la.from_date = current_date
#             la.to_date = to_date
#             la.save(ignore_permissions=True)
#             la.submit()

@frappe.whitelist()
def delete_att():
    ename=frappe.get_all("Employee",{'status':'Active'},['name'])
    for i in ename:
        empid=(i['name'])
        first = frappe.db.sql("""
            SELECT name,creation
            FROM `tabAttendance`
            WHERE employee=%s AND workflow_state='Draft' AND attendance_date='2024-06-01'
            ORDER BY creation ASC 
            LIMIT 1
        """,(empid))
        
        if first:
            if not frappe.db.exists("Attendance",{'employee':empid,'workflow_state':'Pending for Sales Manager','attendance_date':'2024-06-01'}):
                print(first[0][0])
                att_time = first[0][0]
                status = frappe.db.sql("""update `tabAttendance` set workflow_state = 'Pending for Sales Manager' where name = %s""", (att_time,), as_dict=True)


# @frappe.whitelist()
# def joboffer_mail(doc,method):
#     if doc.update_branch==0 and doc.update_offer_date==0:
#         frappe.enqueue(
#             job_offer_email_list, 
#             queue="long",
#             timeout=36000,
#             is_async=True, 
#             now=False, 
#             job_name='Job Offer',
#             enqueue_after_commit=False,
#             name=doc.name,
#             branch_mail=doc.branch_mail,
#             reports_to=doc.reports_to,
#             applicant_email=doc.applicant_email,
#             applicant_name=doc.applicant_name,
#             job_applicant=doc.job_applicant,
#             first_cc=doc.cc1,
#             second_cc=doc.cc2,
#             third_cc=doc.cc3,
#             designation_name = doc.designation,


#         )

@frappe.whitelist()
def job_offer_emails_manual():
    doc = frappe.get_doc("Job Offer","KSL/P-2026-00063")
    # appointment letter mail triggered when job offer is approved
    if doc.update_offer_date==1:
        frappe.sendmail(
            # recipients='pavithra.s@groupteampro.com',
            recipients=doc.applicant_email,
            cc=['amar.p@groupteampro.com','hrops@kblservices.in','kavithabemineni@kblservices.in',doc.branch_mail,doc.cc1,doc.cc2,doc.cc3,doc.cc4,doc.cc],
            subject="Job offer - KBL",
            message="""<p style ="font-family: Calibri, sans-serif;"><b>Dear {} ,</b></p>
                <p style ="font-family: Calibri, sans-serif;">Congratulations….<br>Please find the attached Job offer letter from KBL Services Ltd with updated offer date.
                
                <br><br>
                <br> Regards, <br>  HR Department, <br>KBL Services Ltd,Bengaluru</p>""".format(doc.applicant_name),
            
            attachments=[frappe.attach_print("Job Offer",doc.name,file_name="JobOffer", print_format="Updated Job Offer")]
        )
    elif doc.update_branch==1:
        frappe.sendmail(
            # recipients='pavithra.s@groupteampro.com',
            recipients=doc.applicant_email,
            cc=['amar.p@groupteampro.com','hrops@kblservices.in','kavithabemineni@kblservices.in',doc.branch_mail,doc.cc1,doc.cc2,doc.cc3,doc.cc4,doc.cc],
            subject="Job offer - KBL",
            message="""<p style ="font-family: Calibri, sans-serif;"><b>Dear {} ,</b></p>
                <p style ="font-family: Calibri, sans-serif;">Congratulations….<br>Please find the attached Job offer letter from KBL Services Ltd with updated branch location.
                
                <br><br>
                <br> Regards, <br>  HR Department, <br>KBL Services Ltd,Bengaluru</p>""".format(doc.applicant_name),
            
            attachments=[frappe.attach_print("Job Offer",doc.name,file_name="JobOffer", print_format="Branch updated job offer")]
        )
    else:
        if doc.offer_type == 'Metro Form':
            attachment = frappe.attach_print(
                "Job Offer",
                doc.name,
                file_name=doc.applicant_name,
                print_format="Appointment letter Form"
            )
        else:
            attachment = frappe.attach_print(
                "Job Offer",
                doc.name,
                file_name=doc.applicant_name + " - Non Metro",
                print_format="Appointmnet letter (Non Metro)"
            )
        frappe.sendmail(
            recipients=doc.applicant_email,
            cc=['amar.p@groupteampro.com','hrops@kblservices.in','kavithabemineni@kblservices.in',doc.branch_mail,doc.cc1,doc.cc2,doc.cc3,doc.cc4,doc.cc],
            subject="Appointment Letter - KBL",
            message="""<p style ="font-family: Calibri, sans-serif;"><b>Dear {} ,</b></p>
                <p style ="font-family: Calibri, sans-serif;">Congratulations….<br>Please find the attached appointment letter from KBL Services Ltd.<br><br><b>Documents Required:</b><br>
                1. Marks Sheet: SSLC and PUC, Degree also convocation certificates.<br>
                2. Address Proof: Aadhar and Voter ID, if present address is different, then supporting proof like rental agreement is required.<br>
                3. ID Proof: DL and PAN Card<br>
                4. Work Experience letter.<br><br>
                Background Verification is a mandatory activity for all joiners. If the BGV is positive, meaning all the records, address proofs and criminal verification being done for you should come as all clear.<br><br>
                This is mandatory to have continued employment in KBL Services Limited.<br><br>
                <b>Please ensure fill your BackGround Verification Form <b>immediately</b> using the link below.</b><br>
                https://erp.teamproit.com/bg-entry-form 
                <br><br>
                <br> Regards, <br>  HR Department, <br>KBL Services Ltd,<br>Bengaluru</p><br><p style ="font-family: Calibri, sans-serif;">*This email has been automatically generated. Please do not reply*</p>""".format(doc.applicant_name),
            attachments =[attachment]
            )
        
# @frappe.whitelist()
# def job_offer_emails(doc,method):
#     # appointment letter mail triggered when job offer is approved
#     if doc.update_offer_date==1:
#         frappe.sendmail(
#             # recipients='pavithra.s@groupteampro.com',
#             recipients=doc.applicant_email,
#             cc=['amar.p@groupteampro.com','Chandramoulibharadwaj@kblservices.in','hrops@kblservices.in','kavithabemineni@kblservices.in',doc.branch_mail,doc.cc1,doc.cc2,doc.cc3,doc.cc4,doc.cc],
#             subject="Job offer - KBL",
#             message="""<p style ="font-family: Calibri, sans-serif;"><b>Dear {} ,</b></p>
#                 <p style ="font-family: Calibri, sans-serif;">Congratulations….<br>Please find the attached Job offer letter from KBL Services Ltd with updated offer date.
                
#                 <br><br>
#                 <br> Regards, <br>  HR Department, <br>KBL Services Ltd,Bengaluru</p>""".format(doc.applicant_name),
            
#             attachments=[frappe.attach_print("Job Offer",doc.name,file_name="JobOffer", print_format="Updated Job Offer")]
#         )
#     elif doc.update_branch==1:
#         frappe.sendmail(
#             # recipients='pavithra.s@groupteampro.com',
#             recipients=doc.applicant_email,
#             cc=['amar.p@groupteampro.com','Chandramoulibharadwaj@kblservices.in','hrops@kblservices.in','kavithabemineni@kblservices.in',doc.branch_mail,doc.cc1,doc.cc2,doc.cc3,doc.cc4,doc.cc],
#             subject="Job offer - KBL",
#             message="""<p style ="font-family: Calibri, sans-serif;"><b>Dear {} ,</b></p>
#                 <p style ="font-family: Calibri, sans-serif;">Congratulations….<br>Please find the attached Job offer letter from KBL Services Ltd with updated branch location.
                
#                 <br><br>
#                 <br> Regards, <br>  HR Department, <br>KBL Services Ltd,Bengaluru</p>""".format(doc.applicant_name),
            
#             attachments=[frappe.attach_print("Job Offer",doc.name,file_name="JobOffer", print_format="Branch updated job offer")]
#         )
#     else:
#         if doc.offer_type == 'Back Office':
#             attachment = frappe.attach_print(
#                 "Job Offer",
#                 doc.name,
#                 file_name=doc.applicant_name,
#                 print_format="Back Office"
#             )
#         else:
#             attachment = frappe.attach_print(
#                 "Job Offer",
#                 doc.name,
#                 file_name=doc.applicant_name,
#                 print_format="FOS/CSA"
#             )
#         frappe.sendmail(
#             recipients=doc.applicant_email,
#             cc=['amar.p@groupteampro.com','Chandramoulibharadwaj@kblservices.in','hrops@kblservices.in','kavithabemineni@kblservices.in',doc.branch_mail,doc.cc1,doc.cc2,doc.cc3,doc.cc4,doc.cc],
#             subject="Appointment Letter - KBL",
#             message="""<p style ="font-family: Calibri, sans-serif;"><b>Dear {} ,</b></p>
#                 <p style ="font-family: Calibri, sans-serif;">Congratulations….<br>Please find the attached appointment letter from KBL Services Ltd.<br><br><b>Documents Required:</b><br>
#                 1. Marks Sheet: SSLC and PUC, Degree also convocation certificates.<br>
#                 2. Address Proof: Aadhar and Voter ID, if present address is different, then supporting proof like rental agreement is required.<br>
#                 3. ID Proof: DL and PAN Card<br>
#                 4. Work Experience letter.<br><br>
#                 Background Verification is a mandatory activity for all joiners. If the BGV is positive, meaning all the records, address proofs and criminal verification being done for you should come as all clear.<br><br>
#                 This is mandatory to have continued employment in KBL Services Limited.<br><br>
#                 <b>Please ensure fill your BackGround Verification Form <b>immediately</b> using the link below.</b><br>
#                 https://erp.teamproit.com/bg-entry-form 
#                 <br><br>
#                 <br> Regards, <br>  HR Department, <br>KBL Services Ltd,<br>Bengaluru</p><br><p style ="font-family: Calibri, sans-serif;">*This email has been automatically generated. Please do not reply*</p>""".format(doc.applicant_name),
#             attachments =[attachment]
#             )
    


# @frappe.whitelist()
# def job_offer_email_list(name,applicant_email,applicant_name,job_applicant,branch_mail,reports_to,first_cc,second_cc,third_cc,designation_name):
#     # mail with post joining document attachments are will be triggered when job offer is approved
#     if applicant_email:
#         if designation_name == 'CASA Marketing Associate':
#             # frappe.errprint("Attcahments")
#             frappe.sendmail(
#                 recipients=applicant_email,
#                 cc=['hrops@kblservices.in',branch_mail],
#                 subject="Post Joining Documents",
#                 message="""<p style ="font-family: Calibri, sans-serif;">Dear Sir/Madam,</p>
#                     <p style ="font-family: Calibri, sans-serif;">Kindly find the attached documents for your reference and fill the details present in the format by taking print to complete the joining formalities.
#                     </p><br> <p style ="font-family: Calibri, sans-serif;">Do not revert to this mail, for any queries/updates pls drop a mail to hrops@kblservices.in<br> <br>Regards, <br>  HR Department, <br>KBL Services Ltd, Bengaluru</p>""",
#                 now=True,
#                 attachments=[frappe.attach_print("Job Offer", name,
#                     file_name="Joining Report", print_format="Joining Report"),
#                     frappe.attach_print("Job Offer", name,
#                     file_name="Reporting Form", print_format="Reporting Form"),
#                     frappe.attach_print("Job Offer", name,
#                     file_name="Checklist", print_format="Checklist"),
#                     frappe.attach_print("Job Offer", name,
#                     file_name="Form F GTY", print_format="Form F GTY"),
#                     frappe.attach_print("Job Offer", name,
#                     file_name="Undertaking Form", print_format="Undertaking Form"),
#                     frappe.attach_print("Job Offer", name,
#                     file_name="Employee Joining Kit", print_format="Employee Joining Kit"),
#                     frappe.attach_print("Job Applicant", job_applicant,
#                     file_name="Code of Conduct",print_format="Code of Conduct"),
#                     frappe.attach_print("Job Applicant", job_applicant,
#                     file_name="Code of Conduct Acknowledgement",print_format="Code of Conduct Acknowledgement"),
#                     frappe.attach_print("Job Applicant", job_applicant,
#                     file_name="Attendance Register",print_format="Attendance Register"),
#                     frappe.attach_print("Job Applicant", job_applicant,
#                     file_name="ID Card Request",print_format="ID Card Request"),
#                     frappe.attach_print("Job Applicant", job_applicant,
#                     file_name="Gratuity Policy",print_format="Gratuity Policy"),
#                     frappe.attach_print("Job Offer", name,
#                     file_name="Employee  ESI & PF",print_format="Employee  ESI & PF"),
#                     frappe.attach_print("Job Offer", name,
#                     file_name="Form 11",print_format="Form 11"),
#                     frappe.attach_print("Job Offer", name,
#                     file_name="PF Form",print_format="PF Form")]
#             )
#             # frappe.attach_print("Job Offer", name,
#             #         file_name="PF Opt Out Declaration",print_format="PF Opt Out Declaration")
#             # frappe.attach_print("Job Offer", name,
#                     # file_name="Form 11", print_format="Form 11")
#         else:
#             frappe.sendmail(
#                 # delayed=1,
#                 # recipients = 'jothi.m@groupteampro.com',
#                 recipients=applicant_email,
#                 cc=['hrops@kblservices.in',branch_mail],
#                 subject="Post Joining Documents",
#                 message="""<p style ="font-family: Calibri, sans-serif;">Dear Sir/Madam,</p>
#                     <p style ="font-family: Calibri, sans-serif;">Kindly find the attached documents for your reference and fill the details present in the format by taking print to complete the joining formalities.
#                     </p><br><p style ="font-family: Calibri, sans-serif;">Do not revert to this mail, for any queries/updates pls drop a mail to hrops@kblservices.in<br><br> Regards, <br>  HR Department, <br>KBL Services Ltd, Bengaluru</p>""",
#                 now=True,
#                 attachments=[frappe.attach_print("Job Offer", name,
#                     file_name="Joining Report", print_format="Joining Report"),frappe.attach_print("Job Offer", name,
#                     file_name="Reporting Form", print_format="Reporting Form"),frappe.attach_print("Job Offer", name,
#                     file_name="Checklist", print_format="Checklist"),frappe.attach_print("Job Offer", name,
#                     file_name="Form F GTY", print_format="Form F GTY"),frappe.attach_print("Job Offer", name,
#                     file_name="Undertaking Form", print_format="Undertaking Form"),frappe.attach_print("Job Offer", name,
#                     file_name="Employee Joining Kit", print_format="Employee Joining Kit"),frappe.attach_print("Job Applicant", job_applicant,
#                     file_name="Code of Conduct",print_format="Code of Conduct"),frappe.attach_print("Job Applicant", job_applicant,
#                     file_name="Code of Conduct Acknowledgement",print_format="Code of Conduct Acknowledgement"),frappe.attach_print("Job Applicant", job_applicant,
#                     file_name="Attendance Register",print_format="Attendance Register"),frappe.attach_print("Job Applicant", job_applicant,
#                     file_name="ID Card Request",print_format="ID Card Request"),frappe.attach_print("Job Applicant", job_applicant,
#                     file_name="Gratuity Policy",print_format="Gratuity Policy"),frappe.attach_print("Job Offer", name,
#                     file_name="Employee  ESI & PF",print_format="Employee  ESI & PF"),frappe.attach_print("Job Offer", name,
#                     file_name="Form 11",print_format="Form 11"),frappe.attach_print("Job Offer", name,
#                     file_name="PF Form",print_format="PF Form")]
#             )
#     # frappe.attach_print("Job Offer", name,
#     #                 file_name="Form 11", print_format="Form 11"),
     



def leave_restriction_lwp_before(doc, method):
    # when lwp is applied after an holiday and another leave application is present before the holiday, then it is restricted
    if doc.leave_type=='Leave Without Pay':
        from_date = datetime.strptime(doc.from_date, '%Y-%m-%d') if isinstance(doc.from_date, str) else doc.from_date
        holiday_list = frappe.db.get_value('Employee', doc.employee, 'holiday_list')    
        previous_date = frappe.utils.add_days(from_date, -1)    
        count = 0
        while True:
            count += 1
            # day_of_week = previous_date.weekday()
            # week_number = (previous_date.day - 1) // 7 + 1   
            is_holiday = frappe.db.exists('Holiday', {
                'parent': holiday_list,
                'holiday_date': previous_date.strftime('%Y-%m-%d')
            })
            if not is_holiday:
                break      
            previous_date = frappe.utils.add_days(previous_date, -1) 
        # check any application present on previous day   
        
        existing_leave_from = frappe.db.exists('Leave Application', {
            'employee': doc.employee,
            'name': ('!=', doc.name),
            'from_date': previous_date.strftime('%Y-%m-%d'),
            'leave_type': doc.leave_type,
            'docstatus': ('!=', 2)
        })
        
        existing_leave_to = frappe.db.exists('Leave Application', {
            'employee': doc.employee,
            'name': ('!=', doc.name),
            'to_date': previous_date.strftime('%Y-%m-%d'),
            'leave_type': doc.leave_type,
            'docstatus': ('!=', 2)
        })
        

        if existing_leave_from or existing_leave_to:
            if count != 1:
                frappe.throw('Another leave application found before the holiday')

@frappe.whitelist()
def leave_restriction_lwp_after(doc, method):
    # when lwp is applied before an holiday and another leave application is present after the holiday, then it is restricted
    if doc.leave_type=='Leave Without Pay':
        to_date = datetime.strptime(doc.from_date, '%Y-%m-%d') if isinstance(doc.to_date, str) else doc.to_date
        holiday_list = frappe.db.get_value('Employee', doc.employee, 'holiday_list')    
        next_day = frappe.utils.add_days(to_date, 1)
        count = 0
        while True:
            count += 1
            # day_of_week = next_day.weekday()
            # week_number = (next_day.day - 1) // 7 + 1        
            is_holiday = frappe.db.exists('Holiday', {'parent': holiday_list, 'holiday_date': next_day.strftime('%Y-%m-%d')})
            if not is_holiday:
                break
            next_day = frappe.utils.add_days(next_day, 1)
        # check any application present on next day    
        existing_leave_from = frappe.db.exists('Leave Application', {
            'employee': doc.employee,
            'name':('!=', doc.name),
            'from_date': next_day.strftime('%Y-%m-%d'),
            'leave_type': doc.leave_type,
            'docstatus': ('!=', 2)
        })
        existing_leave_to = frappe.db.exists('Leave Application', {
            'employee': doc.employee,
            'name':('!=', doc.name),
            'to_date': next_day.strftime('%Y-%m-%d'),
            'leave_type': doc.leave_type,
            'docstatus': ('!=', 2)
        })   
        if existing_leave_from or existing_leave_to:
            if count != 1:
                frappe.throw('Another leave application found after the holiday')

# @frappe.whitelist()
# def attachments_applicant(doc,method):
#     # method that bring the attachments from the job applicant and set it in job offer
#     name=doc.name
#     applicant=doc.job_applicant
#     applicant=frappe.get_doc("Job Applicant",applicant)
#     doc=frappe.get_doc("Job Offer",name)
#     doc.pan_card=applicant.pan
#     doc.driving_license=applicant.driving_license_
#     doc.photo_attachment=applicant.image
#     doc.signature=applicant.upload_your_signature
#     doc.permanent_address_proof=applicant.permanent
#     doc.present_address_proof=applicant.present_proof
#     doc.sslc_marksheet=applicant.sslc_mark_sheets
#     doc.marksheet=applicant.puc_
#     doc.graduation_marksheet=applicant.graduation_
#     doc.pg_marksheet=applicant.p_g_
#     doc.previous_appointment_letter=applicant.appointment_letter
#     doc.relieving_letter=applicant.reliving_letter
#     doc.aadhar_=applicant.aadhar_id
#     doc.father_photo=applicant.father_photo
#     doc.mother_photo=applicant.mother_photo
#     doc.save()

frappe.whitelist()
def create_leave_allocations():
    employees = frappe.db.sql("""
        SELECT employee_number, employee_name,date_of_joining
        FROM `tabEmployee`
        WHERE
            date_of_joining BETWEEN %(start_date)s AND %(end_date)s
            AND status = 'Active'
    """, {
        'start_date': '2024-06-01',
        'end_date': '2024-06-24'
    }, as_dict=True)
    for employee in employees:
        current_date=current_date = date.today()
        # current_date = datetime.now().date()
        
        # print(current_date_now)
        joining_year = employee.date_of_joining.year + 1
        to_date = current_date.replace(year=joining_year)
        if not frappe.db.exists("Leave Allocation", {"employee": employee.employee_number, "leave_type": "Privilege Leave"}):
            print(current_date)
            la_privilege = frappe.new_doc("Leave Allocation")
            la_privilege.employee = employee.employee_number
            la_privilege.leave_type = "Privilege Leave"
            la_privilege.new_leaves_allocated = 1.5
            la_privilege.from_date = current_date
            la_privilege.to_date = to_date
            la_privilege.carry_forward = 1
            la_privilege.save(ignore_permissions=True)
            la_privilege.submit()

        if not frappe.db.exists("Leave Allocation", {"employee": employee.employee_number, "leave_type": "Sick Leave"}):
            la_sick = frappe.new_doc("Leave Allocation")
            la_sick.employee = employee.employee_number
            la_sick.leave_type = "Sick Leave"
            la_sick.new_leaves_allocated = 1
            la_sick.from_date = current_date
            la_sick.to_date = to_date
            la_sick.save(ignore_permissions=True)
            la_sick.submit()
# @frappe.whitelist()
# def submit_att():
#     from_date='2024-07-01'
#     to_date='2024-07-31'
# 	att = frappe.db.sql("""select * from `tabAttendance` where attendance_date between '%s' and '%s' """%(from_date,to_date),as_dict=1)
#     for i in att:
# 	    frappe.db.sql("""update `tabAttendance` set workflow_='G' where name="HR-ATT-2024-30851" """,as_dict = True)



# @frappe.whitelist()
# def outward_register_number(employee):
#     frappe.errprint(employee)
#     job_applicant = frappe.db.get_value('Employee', {'name': employee}, 'job_applicant')
#     frappe.errprint(job_applicant)

#     outward_register_number = frappe.db.get_value('Job Offer', {'job_applicant': job_applicant}, 'outward_register_number')
#     if outward_register_number:
#         frappe.errprint(outward_register_number)
#     else:
#         outward_register_number = frappe.db.get_value('Job Offer', {'job_applicant': job_applicant}, 'name')
#         frappe.errprint(outward_register_number)
#         # return job_offer_name
    
#     return outward_register_number


@frappe.whitelist()
def offer_correction():
    checkin = frappe.db.sql("""update `tabJob Offer` set workflow_state='Draft' where name="KSL/P-2024-00176" """,as_dict = True)



# @frappe.whitelist()
# def contract_renewal_alert_notify():
#     # reminder mail about contract end date with line managers in the cc
#     start_date = nowdate()
#     end_date = add_days(nowdate(),30)
#     exp_employees = frappe.db.sql("""
#         SELECT name, employee_name, designation, contract_end_date
#         FROM `tabEmployee` 
#         WHERE contract_end_date BETWEEN %s AND %s
#         AND status = 'Active'
#     """, (start_date, end_date), as_dict=True)
#     for emp in exp_employees: 
#         approvers = []
#         # hod = frappe.db.get_value("Employee", {"name": emp.name}, ["reports_to"])
#         # hod_mail = frappe.db.get_value("Employee", {"name": hod}, ["user_id"]) if hod else None
#         emp_mail = frappe.db.get_value("Employee", {"name": emp.name}, ["user_id"])
#         # hod_name = frappe.db.get_value("Employee", {"name": hod}, ["employee_name"]) 
#         # lm1 = frappe.db.get_value("Employee", {"name": emp.name}, ["line_manager_1"]) 
#         # lm2 = frappe.db.get_value("Employee", {"name": emp.name}, ["line_manager_2"]) 
#         # line_manager_1 = frappe.db.get_value('Employee',{'name':lm1},'user_id') if lm1 else None
#         # line_manager_2 = frappe.db.get_value('Employee',{'name':lm2},'user_id') if lm2 else None
#         # if line_manager_1:
#         #     approvers.append(line_manager_1)
#         # if hod_mail:
#         #     approvers.append(hod_mail)
#         # if line_manager_2:
#         #     approvers.append(line_manager_2)
#         # print (hod)
#         frappe.sendmail(
#                 recipients=emp_mail,
#                 # cc=hod_mail if hod_mail else [], 
#                 cc = ['hrops@kblservices.in'], 
#                 subject='Contract Ending Reminder',
#                 message="""
#                     <p style ="font-family: Calibri, sans-serif;"><b>Dear {}</b></p><br><br>
#                     <p style ="font-family: Calibri, sans-serif;">With reference to your contractual term ending at KBL Services Ltd as {}, 
#                     we would like to inform you that your contract will be ending as on {}
#                     <br>
#                     <br>
#                     We would be pleased to hear your willingness to continue your services with us. Otherwise, kindly do write to us to hrops@kblservices.in regarding the same so that we can proceed with further formalities.
#                     </p><br>
#                     <p style ="font-family: Calibri, sans-serif;">Thanks & Regards,<br>
#                     HR Department,<br>
#                     KBL Services Ltd, Bengaluru<br>
#                     *This email has been automatically generated. Please do not reply*</p>
#                 """.format(emp.employee_name,emp.designation,emp.contract_end_date)
#             )

from datetime import datetime
@frappe.whitelist()
def create_privilege_and_sick_leave_test():
    # sick leave and privilege leaves will be allocated every month on the same date when the employee joined
    current_date = '2025-02-28'
    current_date = datetime.strptime(current_date, '%Y-%m-%d').date()
    emp = frappe.db.sql("""
        SELECT employee_number,employee_name
        FROM `tabEmployee` 
        WHERE 
            DAY(date_of_joining) = %(day)s 
            AND status = 'Active'
    """, {
        'day': current_date.day,
        'month': current_date.month
    })
    joining_year = current_date.year + 1
    to_date = current_date.replace(year=joining_year)
    for e in emp:
        # check for PL allocation to add with existing
        # print(e[0])
        if e[0] =='KSL1814':
            # print(e[0])
            if frappe.db.exists("Leave Allocation", {"employee": e[0],"leave_type": "Privilege Leave","to_date": ('<=',to_date),"docstatus": 1}):
                latest_document = frappe.get_all(
                    "Leave Allocation",
                    filters={
                        "employee": e[0],
                        "leave_type": "Privilege Leave",
                        "to_date": ("<=", to_date),
                        "docstatus": 1,
                    },
                    order_by="to_date desc",
                    limit_page_length=1
                )
                la = frappe.get_doc("Leave Allocation",{'name':latest_document[0].name})
                if la.new_leaves_allocated < 18:
                    allocated_leave  = la.new_leaves_allocated + 1.5
                    allocated_leave_balance = 0
                    if allocated_leave > 18:
                        allocated_leave_balance  = 18 - la.new_leaves_allocated
                    if allocated_leave_balance > 0:
                        allocated_leave = la.new_leaves_allocated + allocated_leave_balance
                    else:
                        allocated_leave_balance = 1.5
                    la.new_leaves_allocated += allocated_leave_balance
                    la.total_leaves_allocated += allocated_leave_balance
                    la.save(ignore_permissions=True)
                    la.submit()   
            # new document created when allocation does not exists
            else:
                la = frappe.new_doc("Leave Allocation")
                la.employee = e[0]
                la.leave_type = "Privilege Leave"
                la.new_leaves_allocated = 1.5
                la.from_date = current_date
                la.to_date = to_date
                la.carry_forward=1
                la.save(ignore_permissions=True)
                la.submit()
            # check for SL allocation to add with existing
            if frappe.db.exists("Leave Allocation", {"employee": e[0],"leave_type": "Sick Leave","to_date": ('<=',to_date),"docstatus": 1}):
                latest_document = frappe.get_all(
                    "Leave Allocation",
                    filters={
                        "employee": e[0],
                        "leave_type": "Sick Leave",
                        "to_date": ("<=", to_date),
                        "docstatus": 1,
                    },
                    order_by="to_date desc",
                    limit_page_length=1
                )
                la = frappe.get_doc("Leave Allocation",{'name':latest_document[0].name})
                if la.new_leaves_allocated < 7:
                    allocated_leave_balance = 0
                    allocated_leave  = la.new_leaves_allocated + 1
                    if allocated_leave > 7:
                        allocated_leave_balance  = 7 - la.new_leaves_allocated
                    if allocated_leave_balance > 0:
                        allocated_leave_balance = allocated_leave_balance
                    else:
                        allocated_leave_balance = 1
                    la.new_leaves_allocated += allocated_leave_balance
                    la.total_leaves_allocated += allocated_leave_balance
                    la.save(ignore_permissions=True)
                    la.submit()   
            # new document created when allocation does not exists
            else:
                la = frappe.new_doc("Leave Allocation")
                la.employee = e[0]
                la.leave_type = "Sick Leave"
                la.new_leaves_allocated = 1
                la.from_date = current_date
                la.to_date = to_date
                la.save(ignore_permissions=True)
                la.submit()
        
@frappe.whitelist(allow_guest=True)
def validate_kb(file_url):
    file_size = frappe.db.get_value('File', {'file_url': file_url}, ['file_size'])
    if file_size and file_size < 10240:
        return 'Not Allow'
    return 'Allow'

# @frappe.whitelist()
# def trigger_email_for_pf_activation(name, employee_name, user_id):
#     attachments = [frappe.attach_print("Employee", name, 
#         file_name='PF Account Activation', print_format="PF Account Activation")]
    
#     frappe.sendmail(
#         sender='hr@kblservices.in',
#         recipients=[user_id],
#         # recipients=['jothi.m@groupteampro.com'],
#         subject="PF Account Activation",
#         message="""<p style ="font-family: Calibri, sans-serif;">Dear {},</p>
#             <p style ="font-family: Calibri, sans-serif;">With reference to your Provident Fund Account, kindly activate your PF account using the attached document and follow the steps mentioned.</p>
#             <br>
#             <br>
#             <br>
#             <p style ="font-family: Calibri, sans-serif;">For any further queries, please place a mail for call back.</p>
#             <br>
#             <br>
#             <br><p style ="font-family: Calibri, sans-serif;">Regards,<br>KBL Services Limited</p>""".format(employee_name),
#         now=True,
#         attachments=attachments
#     )
#     return "ok"


# import re
# @frappe.whitelist()
# def update_events(doc, method):
#     event = frappe.get_doc("Event", {
#         'for_date': getdate(today()),
#         'description': doc.leave_approver
#     })
#     if event and event.subject:
#         match = re.search(r'Pending Leave Applications: (\d+)', event.subject)
#         if match:
#             current_count = int(match.group(1))
#             new_count = max(current_count - 1, 0)  
#             event.subject = f"Pending Leave Applications: {new_count}"
#             event.save()

# @frappe.whitelist()
# def remove_events(doc, method):
#     if doc.workflow_state=='Pending For Leave Approver':
#         event = frappe.get_doc("Event", {
#             'for_date': getdate(today()),
#             'description': doc.leave_approver
#         })
#         if event and event.subject:
#             match = re.search(r'Pending Leave Applications: (\d+)', event.subject)
#             if match:
#                 current_count = int(match.group(1))
#                 new_count = max(current_count - 1, 0)  
#                 event.subject = f"Pending Leave Applications: {new_count}"
#                 event.save()

@frappe.whitelist()
def create_events():
    # Before creating delete the old documents
    all_events=frappe.db.get_all("Event",{'event_category':'Event'},['name'])
    for a in all_events:
        old_event=frappe.get_doc('Event',a.name)
        old_event.delete()
    # For leave application
    leave_applications = frappe.db.get_all("Leave Application",{"workflow_state": "Pending For Leave Approver"},["name", "leave_approver"])
    approver_data = {}
    for app in leave_applications:
        approver = app.leave_approver
        if approver:
            if approver not in approver_data:
                approver_data[approver] = []
            approver_data[approver].append(app.name)
    for approver, doc_names in approver_data.items():
            event = frappe.get_doc({
                "doctype": "Event",
                "subject": f"Pending Leave Applications: {len(doc_names)}",
                'description':approver,
                "event_type": "Private",
                "owner": approver,
                "all_day":1,
                "send_reminder":0,
            })
            event.insert(ignore_permissions=True)
    # For job Applicant
    job_applicant = frappe.db.get_all("Job Applicant", {"workflow_state": "Review"}, ["name"])
    if job_applicant:
        hr_users = frappe.get_all("Has Role",{"role": "HR Manager","parenttype": "User"},["parent as name"],distinct=True)
        for user in hr_users:
            if frappe.db.exists("User",{'name':user.name,'enabled':1}):
                event = frappe.get_doc({
                    "doctype": "Event",
                    "subject": f"Job Applications in Review: {len(job_applicant)}",
                    "description": user.name,
                    "event_type": "Private",
                    "owner": user.name,
                    "all_day":1,
                    "send_reminder":0,
                })
                event.insert(ignore_permissions=True)
    ceo_approval = frappe.db.get_all("Job Applicant", {"workflow_state":"Approved by HR"}, ["name"])
    if ceo_approval:
        event = frappe.get_doc({
            "doctype": "Event",
            "subject": f"Job Applications Pending for CEO: {len(ceo_approval)}",
            "description": "chandramoulibharadwaj@kblservices.in",
            "event_type": "Private",
            "owner": "chandramoulibharadwaj@kblservices.in",
            "all_day":1,
            "send_reminder":0,
        })
        event.insert(ignore_permissions=True)
    # For job offer
    job_offer = frappe.db.get_all("Job Offer", 
        {"workflow_state": ('in',('Pending for HR','Draft'))}, 
        ["name"]
    )
    if job_offer:
        hr_users = frappe.get_all("Has Role",{"role": "HR Manager","parenttype": "User"},["parent as name"],distinct=True)
        for user in hr_users:
            if frappe.db.exists("User",{'name':user.name,'enabled':1}):
                event = frappe.get_doc({
                    "doctype": "Event",
                    "subject": f"Job Offers Pending for HR and in Draft: {len(job_offer)}",
                    "description": user.name,
                    "event_type": "Private",
                    "owner": user.name,
                    "all_day":1,
                    "send_reminder":0,
                })
                event.insert(ignore_permissions=True)
    ceo_pending = frappe.db.get_all("Job Offer", {"workflow_state": "Pending for CEO"}, ["name"])
    if ceo_pending:
        event = frappe.get_doc({
            "doctype": "Event",
            "subject": f"Job Offers Pending for CEO: {len(ceo_pending)}",
            "description": "chandramoulibharadwaj@kblservices.in",
            "event_type": "Private",
            "owner": "chandramoulibharadwaj@kblservices.in",
            "all_day":1,
            "send_reminder":0,
        })
        event.insert(ignore_permissions=True)
    # For warning letter and PIP
    documents_list=['Warning Letter','Performance Improvement Plan']
    for do in documents_list:
        docnames = frappe.db.get_all(do, {"workflow_state": ('in',('Pending for HR','Draft'))},["name"])
        if docnames:
            hr_users = frappe.get_all("Has Role", 
                filters={"role": "HR Manager","parenttype": "User"}, 
                fields=["parent as name"],  
                distinct=True
            )
            for user in hr_users:
                if do=='Performance Improvement Plan':
                    dname='PIP'
                else:
                    dname=do
                if frappe.db.exists("User",{'name':user.name,'enabled':1}):
                    event = frappe.get_doc({
                        "doctype": "Event",
                        "subject": f"{dname} Pending for HR and in Draft: {len(docnames)}",
                        "description": user.name,
                        "event_type": "Private",
                        "owner": user.name,
                        "all_day":1,
                        "send_reminder":0,
                    })
                    event.insert(ignore_permissions=True)
        ceo_pending = frappe.db.get_all(do, {"workflow_state": "Pending for CEO"}, ["name"])
        if ceo_pending:
            if do=='Performance Improvement Plan':
                    dname='PIP'
            else:
                dname=do
            event = frappe.get_doc({
                "doctype": "Event",
                "subject": f"{dname} Pending for CEO: {len(ceo_pending)}",
                "description": "chandramoulibharadwaj@kblservices.in",
                "event_type": "Private",
                "owner": "chandramoulibharadwaj@kblservices.in",
                "all_day":1,
                "send_reminder":0,
            })
            event.insert(ignore_permissions=True)
    # For Transfer, Resignation and No due
    docs=['Transfer Letter','No Due','Resignation Form']
    for d in docs:
        workflow=['Pending for HOD','Pending for HR']
        for w in workflow:
            docnames = frappe.db.get_all(d, 
                {"workflow_state": w}, 
                ["name"]
            )
            if docnames:
                if w=='Pending for HOD':
                    role='HOD'
                else:
                    role='HR Manager'
                hr_users = frappe.get_all("Has Role", 
                    filters={"role": role,"parenttype": "User"}, 
                    fields=["parent as name"],  
                    distinct=True
                )
                for user in hr_users:
                    if frappe.db.exists("User",{'name':user.name,'enabled':1}):
                        event = frappe.get_doc({
                            "doctype": "Event",
                            "subject": f"{d} {w}: {len(docnames)}",
                            "description": user.name,
                            "event_type": "Private",
                            "owner": user.name,
                            "all_day":1,
                            "send_reminder":0,
                        })
                        event.insert(ignore_permissions=True)
    balance=['Transfer Letter','No Due','Resignation Form']
    for bal in balance:
        ceo = frappe.db.get_all(bal, {"workflow_state": "Pending for CEO"}, ["name"])
        if ceo:
            event = frappe.get_doc({
                "doctype": "Event",
                "subject": f"{bal} Pending for CEO: {len(ceo)}",
                "description": "chandramoulibharadwaj@kblservices.in",
                "event_type": "Private",
                "owner": "chandramoulibharadwaj@kblservices.in",
                "all_day":1,
                "send_reminder":0,
            })
            event.insert(ignore_permissions=True)

@frappe.whitelist()
def create_hooks_event():
	job = frappe.db.exists('Scheduled Job Type', 'create_privilege_leave')
	if not job:
		sjt = frappe.new_doc("Scheduled Job Type")
		sjt.update({
			"method": 'kbl.leave_custom.create_privilege_leave',
			"frequency": 'Monthly',
			
		})
		sjt.save(ignore_permissions=True)

@frappe.whitelist()
def get_user_roles(user=None):
    if not user:
        user = frappe.session.user

    roles = frappe.get_all("Has Role",
        filters={"parent": user},
        fields=["role"]
    )
    return [r.role for r in roles]

# @frappe.whitelist()
# def create_salary_structure_assignment(doc, method):
#    if doc.name and doc.salary_structure:
#        if frappe.db.exists("Salary Structure",{'name':doc.salary_structure,'is_active':'Yes','docstatus':1}):
#         #    structure = frappe.db.get_value("Salary Structure",{'name':doc.designation},'name')
#            assignment = frappe.new_doc("Salary Structure Assignment")
#            assignment.employee =  doc.name
#            assignment.employee_name = doc.employee_name
#            assignment.department = doc.department
#            assignment.desigantion = doc.designation
#            assignment.company = doc.company
#            assignment.salary_structure = doc.salary_structure
#            assignment.from_date = doc.date_of_joining
#            assignment.base = doc.basic
#            assignment.save(ignore_permissions=True)
#            assignment.submit()

# @frappe.whitelist()
# def validate_temp_code(doc, method=None):
#     if doc.temp_code:
#         main_employees = frappe.get_all("Employee",
#                                         filters={"position_code": doc.position_code, "temp_code": ""},
#                                         pluck="name")
#         if main_employees:
#             resigned = frappe.get_all("Resignation Form",
#                                       filters={"employee": ["in", main_employees]},
#                                       pluck="name")
#             if not resigned:
#                 frappe.throw("Temp Code can only be assigned if at least one main employee in this Position Code has applied resignation.")

# @frappe.whitelist()
# def employee_validate(doc, method):
#     # 1. Cannot select both position_code and temp_code
#     if doc.position_code and doc.temp_code:
#         frappe.throw("You can select either Position Code or Temp Code, not both.")

#     # 2. Temp Code checks
#     if doc.temp_code:
#         temp = frappe.get_doc("Temp Code", doc.temp_code)
#         position_code = temp.position_code

#         employees = frappe.get_all("Employee",
#             filters={"position_code": position_code},
#             fields=["name", "employee_name"]
#         )

#         invalid_employees = []
#         for emp in employees:
#             res_forms = frappe.get_all("Resignation Form",
#                 filters={"employee": emp.name, "docstatus": ["!=", 2]},
#                 fields=["name"]
#             )
#             if not res_forms:
#                 invalid_employees.append(emp.employee_name)
#         if invalid_employees:
#             frappe.throw(
#                 f"Cannot assign this Temp Code. Employee(s) {', '.join(invalid_employees)} in Position Code {position_code} do not have a Resignation Form."
#             )

#         other_emp = frappe.get_all("Employee",
#             filters={"temp_code": doc.temp_code, "status": "Active", "name": ["!=", doc.name]},
#             fields=["name"]
#         )
#         if other_emp:
#             frappe.throw(f"Temp Code '{doc.temp_code}' is already assigned to another active employee.")

#     # 3. Position Code check
#     if doc.position_code:
#         other_emp = frappe.get_all("Employee",
#             filters={"position_code": doc.position_code, "status": "Active", "name": ["!=", doc.name]},
#             fields=["name"]
#         )
#         if other_emp:
#             frappe.throw(f"Position Code '{doc.position_code}' is already assigned to another active employee.")

#     # 4. Sub Code check
#     if doc.sub_code:
#         other_emp = frappe.get_all("Employee",
#             filters={"sub_code": doc.sub_code, "status": "Active", "name": ["!=", doc.name]},
#             fields=["name"]
#         )
#         if other_emp:
#             frappe.throw(f"Sub Code '{doc.sub_code}' is already assigned to another active employee.")

import frappe

@frappe.whitelist()
def get_workflow_notifications():
    """
    Fetch workflow notifications (Activity records not yet seen by user).
    If count changed or new items found, update/create Activity entries.
    """
    user = frappe.session.user
    roles = frappe.get_roles(user)
    notifications = []

    # --- Helper to fetch unseen Activity docs ---
    def unseen_docs(filters):
        """
        Fetch Activity docs that the current user has not seen.
        Handles `seen_by` as a child table.
        """
        activity_list = frappe.get_all(
            "Today Approval",
            filters=filters,
            fields=["name", "workflow_state", "documnet_type", "count"]
        )

        unseen = []
        for d in activity_list:
            doc = frappe.get_doc("Today Approval", d.name)
            seen_users = [row.user for row in (doc.seen_by or [])]
            if user not in seen_users:
                unseen.append(d)
        return unseen

    # --- Define all workflow notification rules ---
    rules = []

    # 🟦 Leave Application (filtered by logged-in approver)
    rules.append({
        "doctype": "Leave Application",
        "workflow_state": "Pending For Leave Approver",
        "title": "Leave Applications (Pending for Approver)",
        "filters": {
            "workflow_state": "Pending For Leave Approver",
            "leave_approver": user
        }
    })

    # 🟦 Job Applicant
    if "HR Manager" in roles and user !='chandramoulibharadwaj@kblservices.in':
        rules.append({
            "doctype": "Job Applicant",
            "workflow_state": "Review",
            "title": "Job Applications (Pending for Review)",
            "filters": {"workflow_state": "Review"}
        })
    elif user == "chandramoulibharadwaj@kblservices.in":
        rules.append({
            "doctype": "Job Applicant",
            "workflow_state": "Approved by HR",
            "title": "Job Applications (Pending for CEO)",
            "filters": {"workflow_state": "Approved by HR"}
        })

    # 🟦 Job Offer
    if "HR Manager" in roles and user != "chandramoulibharadwaj@kblservices.in":
        job_offer_states = ["Pending for HR", "Draft"]
    elif user == "chandramoulibharadwaj@kblservices.in":
        job_offer_states = ["Pending for CEO"]
    else:
        job_offer_states =[]
    for state in job_offer_states:
        rules.append({
            "doctype": "Job Offer",
            "workflow_state": state,
            "title": f"Job Offers ({state})",
            "filters": {"workflow_state": state}
        })

    # # 🟦 Warning Letter / Performance Improvement Plan
    # docs = ["Performance Improvement Plan"]
    # for doctype in docs:
    #     if "HR Manager" in roles and user !='chandramoulibharadwaj@kblservices.in':
    #         states = ["Pending for HR", "Draft"]
    #     elif user == "chandramoulibharadwaj@kblservices.in":
    #         states = ["Pending for CEO"]
    #     else:
    #         states =[]
    #     for state in states:
    #         # display_name = "PIP" if doctype == "Performance Improvement Plan" else doctype
    #         rules.append({
    #             "doctype": doctype,
    #             "workflow_state": state,
    #             "title": f"{doctype}  ({state})",
    #             "filters": {"workflow_state": state}
    #         })

    # Performance Improvement Plan
    doctype = "Performance Improvement Plan"
    display_name = "PIP"

    rules.append({
        "doctype": doctype,
        "workflow_state": None,
        "title": f"{display_name} (Draft)",
        "filters": {"docstatus": 0}
    })

    # 🟦 Warning Letter 
    docs = ["Warning Letter"]
    for doctype in docs:
        if "HR Manager" in roles and user !='chandramoulibharadwaj@kblservices.in':
            states = ["Pending for HR", "Draft"]
        elif user == "chandramoulibharadwaj@kblservices.in":
            states = ["Pending for CEO"]
        else:
            states =[]
        for state in states:
            # display_name = "PIP" if doctype == "Performance Improvement Plan" else doctype
            rules.append({
                "doctype": doctype,
                "workflow_state": state,
                "title": f"{doctype}  ({state})",
                "filters": {"workflow_state": state}
            })


    # 🟦 Transfer / No Due / Resignation
    docs = ["Transfer Letter", "No Due", "Resignation Form"]
    for doctype in docs:
        states = []
        if ("HR Manager" in roles and user !='chandramoulibharadwaj@kblservices.in') or ("HOD" in roles and user not in ['chandramoulibharadwaj@kblservices.in','vijay@kblservices.in']):
            states += ["Pending for HOD", "Pending for HR"]
        if user == "chandramoulibharadwaj@kblservices.in":
            states += ["Pending for CEO"]
        for state in states:
            rules.append({
                "doctype": doctype,
                "workflow_state": state,
                "title": f"{doctype} ({state})",
                "filters": {"workflow_state": state}
            })

    # --- Process each rule ---
    frappe.errprint(f"Total rules: {len(rules)}")

    for rule in rules:
        create_or_update_activity(
            doctype=rule["doctype"],
            workflow_state=rule["workflow_state"],
            title=rule["title"],
            filters=rule["filters"],
            user=user
        )

        unseen = unseen_docs({
            "documnet_type": rule["doctype"],
            "workflow_state": rule["workflow_state"],
            "disabled": 0,
            "user":user,
            "expired_on":today()
        })

        for doc in unseen:
            notifications.append({
                "title": rule["title"],
                "count": doc.count,
                "doctype": rule["doctype"],
                "docname": doc.name,
                "workflow_state": doc.workflow_state,
                "user":user
            })

    return notifications

@frappe.whitelist()
def create_or_update_activity(doctype, workflow_state, title, filters,user):
    """
    Create or update an Activity record for a workflow group.
    - If the count has changed, disable old and create new one.
    """
    # ✅ Use filters as-is (may include leave_approver=user)
    current_count = len(frappe.get_all(doctype, filters=filters))
    frappe.errprint(doctype)
    json_str = json.dumps(filters)
    like_pattern = f'{json_str[1:-1]}'  # remove outer {} for partial match

    last_activity = frappe.get_all(
        "Today Approval",
        filters={
            "documnet_type": doctype,
            "disabled": 0,
            "expired_on": today(),
            "workflow_state":workflow_state,
            "user":user
        },
        fields=["name", "count", "filters_json"],
        order_by="creation desc",
        limit_page_length=1
    )
    
    current_count =len(frappe.db.get_all(doctype, filters=filters))
    
    # ✅ Convert filters to JSON for storage (optional)
    filters_json = frappe.as_json(filters)
    frappe.errprint(like_pattern)
    temp = True
    if last_activity:
        frappe.errprint(last_activity[0].get("filters_json"))
        last_activity = last_activity[0]
        frappe.errprint(last_activity.get("filters_json"))
        if last_activity.count == current_count and last_activity.get("filters_json") == filters_json:
            temp = False
        else:
            temp = True
            frappe.db.set_value("Today Approval", last_activity.name, "disabled", 1)
            frappe.db.commit()

    if current_count > 0 and temp:
        act = frappe.new_doc("Today Approval")
        act.documnet_type = doctype
        act.message = title
        act.title = title
        act.workflow_state = workflow_state
        act.user=user
        act.count = current_count
        act.disabled = 0
        act.expired_on = today()
        act.filters_json = filters_json  
        act.insert(ignore_permissions=True)
        frappe.db.commit()


@frappe.whitelist()
def mark_notification_seen(doctype, docname):
    """Mark an Activity as seen by the current user."""
    doc = frappe.get_doc("Today Approval", docname)  # <-- Use fixed doctype
    if not doc.get("seen_by"):
        doc.seen_by = []
    seen_users = [row.user for row in doc.seen_by]
    if frappe.session.user not in seen_users:
        doc.append("seen_by", {"user": frappe.session.user})
        doc.save(ignore_permissions=True)
        frappe.db.commit()


@frappe.whitelist()
def trigger_activity_update(doc, method):
    frappe.errprint('Testtt')
    if hasattr(doc, "workflow_state"):
        create_or_update_activity(
            doctype=doc.doctype,
            workflow_state=doc.workflow_state,
            title=f"{doc.doctype} ({doc.workflow_state})",
            filters={"workflow_state": doc.workflow_state}
        )

import frappe
from frappe.utils import today

@frappe.whitelist()
def delete_today_approval_docs():
    docs_to_delete = frappe.get_all(
        "Today Approval",
        fields=["name"]
    )

    deleted_count = 0
    for doc in docs_to_delete:
        frappe.delete_doc("Today Approval", doc.name, force=True)
        deleted_count += 1

    frappe.msgprint(f"Deleted {deleted_count} 'Today Approval' documents.")
    return deleted_count


@frappe.whitelist()
def update_reports_to():
    frappe.db.set_value("Employee","KSL0415","employee_number","KSL0415")

@frappe.whitelist()
def job_offer_emails_manual():
    doc=frappe.get_doc('Job Offer','KSL/P-2025-00418')
    name=doc.name
    branch_mail=doc.branch_mail
    reports_to=doc.reports_to
    applicant_email=doc.applicant_email
    applicant_name=doc.applicant_name
    job_applicant=doc.job_applicant
    first_cc=doc.cc1
    second_cc=doc.cc2
    third_cc=doc.cc3
    designation_name = doc.designation
    job_offer_email_list(name,applicant_email,applicant_name,job_applicant,branch_mail,reports_to,first_cc,second_cc,third_cc,designation_name)
    

@frappe.whitelist()
def create_max_pl():
    current_date = date.today()
    day = current_date.day
    month = current_date.month
    last_day = calendar.monthrange(current_date.year, month)[1]
    # if day == last_day:
    #     emp = frappe.db.sql("""
    #         SELECT name, employee_name, date_of_joining, custom_max_pl_allowed
    #         FROM `tabEmployee` 
    #         WHERE 
    #             DAY(date_of_joining) = DAY(LAST_DAY(date_of_joining))
    #             AND status = 'Active'
    #     """)
    # else:
    #     emp = frappe.db.sql("""
    #         SELECT name, employee_name, date_of_joining, custom_max_pl_allowed
    #         FROM `tabEmployee` 
    #         WHERE 
    #             DAY(date_of_joining) = %(day)s 
    #             AND status = 'Active'
    #     """, {
    #         'day': day
    #     })
    joining_year = current_date.year + 1
    to_date = current_date.replace(year=joining_year)
    emp = ["KSL0427", "KSL0003", "KSL00000"]
    for employee in emp:
        print(emp)
        # employee = e[0]
        # custom_max_pl_allowed = e[3]
        custom_max_pl_allowed = frappe.db.get_value(
        "Employee",
        employee,
        "custom_max_pl_allowed"
    )

        if frappe.db.exists("Leave Allocation", {
            "employee": employee,
            "leave_type": "Privilege Leave",
            "to_date": ('<=', to_date),
            "docstatus": 1
        }):
            latest_document = frappe.get_all(
                "Leave Allocation",
                filters={
                    "employee": employee,
                    "leave_type": "Privilege Leave",
                    "to_date": ("<=", to_date),
                    "docstatus": 1,
                },
                order_by="to_date desc",
                limit_page_length=1
            )
            la = frappe.get_doc("Leave Allocation", latest_document[0].name)
            if custom_max_pl_allowed == 1:
                allocated_leave_balance = 1.5
            else:
                if la.new_leaves_allocated < 18:
                    allocated_leave_balance = min(1.5, 18 - la.new_leaves_allocated)
                else:
                    allocated_leave_balance = 0
            if allocated_leave_balance > 0:
                la.new_leaves_allocated += allocated_leave_balance
                la.total_leaves_allocated += allocated_leave_balance
                la.save(ignore_permissions=True)
        else:
            la = frappe.new_doc("Leave Allocation")
            la.employee = employee
            la.leave_type = "Privilege Leave"
            la.new_leaves_allocated = 1.5
            la.from_date = current_date
            la.to_date = to_date
            la.carry_forward = 1
            la.save(ignore_permissions=True)
            la.submit()

        # if frappe.db.exists("Leave Allocation", {
        #     "employee": employee,
        #     "leave_type": "Sick Leave",
        #     "to_date": ('<=', to_date),
        #     "docstatus": 1
        # }):
        #     latest_document = frappe.get_all(
        #         "Leave Allocation",
        #         filters={
        #             "employee": employee,
        #             "leave_type": "Sick Leave",
        #             "to_date": ("<=", to_date),
        #             "docstatus": 1,
        #         },
        #         order_by="to_date desc",
        #         limit_page_length=1
        #     )
        #     la = frappe.get_doc("Leave Allocation", latest_document[0].name)

        #     if la.new_leaves_allocated < 7:
        #         allocated_leave_balance = min(1, 7 - la.new_leaves_allocated)
        #         la.new_leaves_allocated += allocated_leave_balance
        #         la.total_leaves_allocated += allocated_leave_balance
        #         la.save(ignore_permissions=True)
        #         la.submit()
        # else:
        #     la = frappe.new_doc("Leave Allocation")
        #     la.employee = employee
        #     la.leave_type = "Sick Leave"
        #     la.new_leaves_allocated = 1
        #     la.from_date = current_date
        #     la.to_date = to_date
        #     la.save(ignore_permissions=True)
        #     la.submit()