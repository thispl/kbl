# Copyright (c) 2024, TEAMPRO and contributors
# For license information, please see license.txt

import frappe
from frappe.utils import date_diff, add_months,today ,nowtime,nowdate, format_date, add_days
from frappe.model.document import Document

class PerformanceImprovementPlan(Document):
    pass
@frappe.whitelist()
def trigger_mail(name):
    doc = frappe.get_doc('Performance Improvement Plan',name)
    # doc_count=frappe.db.sql("select count(*) as count from `tabPerformance Improvement Plan` where employee = '%s'"%(doc.employee),as_dict=True)
    # if doc_count[0].count > 2:
    if not doc.minimum_score:
        doc.minimum_score=0
    if not doc.achieved_points:
        doc.achieved_points=0
    if float(doc.minimum_score) > float(doc.achieved_points) or doc.target_based==1:
        if doc.branch_manager_mail_id:
            pip_mail(doc.name,doc.employee,doc.branch_manager_mail_id,doc.employee_name,doc.cc1,doc.cc2,doc.cc3,doc.relieving_from_the_services_of_the_company,doc.target_based)
        else:
            pip_mail(doc.name,doc.employee,None,doc.employee_name,doc.cc1,doc.cc2,doc.cc3,doc.relieving_from_the_services_of_the_company,doc.target_based)


DEFAULT_PIP_CC = [
    "rajkumar@kblservices.in",
    "kavithabemineni@kblservices.in",
    "vijay@kblservices.in",
]


@frappe.whitelist()
def pip_mail(name, employee, branch_manager_mail_id, emp_name, cc1, cc2, cc3,
             relieving_from_the_services_of_the_company, target):
    # method send the mail along with PIP print format
    date = today()

    # existing cc recipients + branch manager
    cc_list = [branch_manager_mail_id, cc1, cc2, cc3]

    # default cc recipients
    cc_list += DEFAULT_PIP_CC

    # drop blanks/None and de-duplicate while preserving order
    seen = set()
    cc_list = [
        e.strip() for e in cc_list
        if e and e.strip() and not (e.strip().lower() in seen or seen.add(e.strip().lower()))
    ]

    user_id = frappe.get_value('Employee', {"name": employee}, ['user_id'])

    # make sure the recipient isn't also in cc
    cc_list = [e for e in cc_list if e.lower() != (user_id or '').lower()]

    if target:
        attachments = [frappe.attach_print("Performance Improvement Plan", name,
            file_name=name, print_format="PIP Target")]
    elif relieving_from_the_services_of_the_company:
        attachments = [frappe.attach_print("Performance Improvement Plan", name,
            file_name=name, print_format="Performance Improvement Plan")]
    else:
        attachments = [frappe.attach_print("Performance Improvement Plan", name,
            file_name=name, print_format="PIP Letter")]

    frappe.sendmail(
        sender='hr@kblservices.in',
        recipients=[user_id],
        cc=cc_list,
        subject="PIP Letter",
        message="""<p style="font-family:Calibri, sans-serif;">Dear {},</p>
            <p style="font-family:Calibri, sans-serif;">Please find the attached PIP Letter for your information &amp; records.
            </p><p style="font-family:Calibri, sans-serif;">Kindly go through the letter to know your performance target for this month.</p><p style="font-family:Calibri, sans-serif;">For any assistance kindly contact your Business Manager/HR Department.</p><p style="font-family:Calibri, sans-serif;">Thanks &amp; Regards <br>HR Department,<br>KBL Service Ltd, Bengaluru</p><br><p style="font-family:Calibri, sans-serif;">*This email has been automatically generated. Please do not reply*</p>""".format(emp_name),
        now=True,
        attachments=attachments
    )   

# @frappe.whitelist()
# def pip_mail(name,employee,branch_manager_mail_id,emp_name,cc1,cc2,cc3,relieving_from_the_services_of_the_company,target):
#     # method send the mail along with PIP print format
#     date = today()
#     print(date)
#     cc=''
#     cc_1=''
#     cc_2=''
#     cc_3=''
#     if cc1 is not None:
#         cc_1=cc1
#     if cc2 is not None:
#         cc_2=cc2
#     if cc3 is not None:
#         cc_3=cc3
#     if branch_manager_mail_id is not None:
#         cc=branch_manager_mail_id
#     user_id = frappe.get_value('Employee',{ "name":employee},['user_id'])
#     if target:
#         attachments=[frappe.attach_print("Performance Improvement Plan", name,
#             file_name=name, print_format="PIP Target")]
#     elif relieving_from_the_services_of_the_company:
#         attachments=[frappe.attach_print("Performance Improvement Plan", name,
#             file_name=name, print_format="Performance Improvement Plan")]
#     else:
#         attachments=[frappe.attach_print("Performance Improvement Plan", name,
#             file_name=name, print_format="PIP Letter")]
#     frappe.sendmail(
#         sender='hr@kblservices.in',
        
#         recipients=[user_id],
#         cc = [cc,cc_1,cc_2,cc_3],
#         # recipients = ['jothi.m@groupteampro.com'],
#         subject="PIP Letter",
#         message="""<p style="font-family:Calibri, sans-serif;">Dear {},</p>
#             <p style="font-family:Calibri, sans-serif;">Please find the attached PIP Letter for your information & records.
#             </p><p style="font-family:Calibri, sans-serif;">Kindly go through the letter to know your performance target for this month.</p><p style="font-family:Calibri, sans-serif;">For any assistance kindly contact your Business Manager/HR Department.</p><p style="font-family:Calibri, sans-serif;">Thanks & Regards <br>HR Department,<br>KBL Service Ltd, Bengaluru</p><br><p style="font-family:Calibri, sans-serif;">*This email has been automatically generated. Please do not reply*</p>""".format(emp_name),
#         now=True,
#         attachments=attachments
#     )

@frappe.whitelist()
def get_application_date(employee):
    job_applicant = frappe.db.get_value('Employee',{'name':employee},['job_applicant'])
    if job_applicant:
        return frappe.db.get_value('Job Applicant',{'name':job_applicant},['date'])
    


@frappe.whitelist()
def get_monthly_points(doc):
    # method to create table with the previous month and current month points
    pips=frappe.db.get_all("Performance Improvement Plan",{'employee':doc.employee,'docstatus':['!=',2]},['*'],order_by='creation DESC', page_length = 3)
    data = '<table border=1>'
    months = []
    points = []
    
    for p in pips:
        month = frappe.utils.get_datetime(p.month).strftime("%B-%y")
        months.append(month)
        points.append(str(p.achieved_points))
    data += '<tr>'
    for month in months:
        data += f'<td style="background-color:#808080"><b>{month}</b></td>'
    data += '</tr>'
    data += '<tr>'
    for point in points:
        data += f'<td>{point}</td>'
    data += '</tr>'
    
    data += '</table>'
    return data


@frappe.whitelist()
def get_count(doc):
    # method to count pip documents
    count=frappe.db.count("Performance Improvement Plan",{'employee':doc.employee})
    # count = frappe.db.count("Performance Improvement Plan", {'employee': doc.get('employee')})

    return count

import datetime
import calendar
@frappe.whitelist()
def get_date(doc):
    # method to split the date for pip mail
    date_str = frappe.db.sql("""SELECT month FROM `tabPerformance Improvement Plan` WHERE employee = %s ORDER BY month DESC LIMIT 1""", (doc.employee,), as_dict=True)

    date = date_str[0]['month']
    month = date.month + 1
    year = date.year
    if month == 13:
        month = 1
        year += 1
    last_day = calendar.monthrange(year, month)[-1]
    new_date = str(last_day) + '-' + str(month) +'-'+str(year)
    # new_date = datetime.datetime(year, month, last_day)
    return new_date
