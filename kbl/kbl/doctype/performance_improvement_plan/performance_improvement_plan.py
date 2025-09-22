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
        

@frappe.whitelist()
def pip_mail(name,employee,branch_manager_mail_id,emp_name,cc1,cc2,cc3,relieving_from_the_services_of_the_company,target):
    # method send the mail along with PIP print format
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
    if target:
        attachments=[frappe.attach_print("Performance Improvement Plan", name,
            file_name=name, print_format="PIP Target")]
    elif relieving_from_the_services_of_the_company:
        attachments=[frappe.attach_print("Performance Improvement Plan", name,
            file_name=name, print_format="Performance Improvement Plan")]
    else:
        attachments=[frappe.attach_print("Performance Improvement Plan", name,
            file_name=name, print_format="PIP Letter")]
    frappe.sendmail(
        sender='hr@kblservices.in',
        
        recipients=[user_id],
        cc = [cc,cc_1,cc_2,cc_3],
        # recipients = ['jothi.m@groupteampro.com'],
        subject="PIP Letter",
        message="""<p style="font-family:Calibri, sans-serif;">Dear {},</p>
            <p style="font-family:Calibri, sans-serif;">Please find the attached PIP Letter for your information & records.
            </p><p style="font-family:Calibri, sans-serif;">Kindly go through the letter to know your performance target for this month.</p><p style="font-family:Calibri, sans-serif;">For any assistance kindly contact your Business Manager/HR Department.</p><p style="font-family:Calibri, sans-serif;">Thanks & Regards <br>HR Department,<br>KBL Service Ltd, Bengaluru</p><br><p style="font-family:Calibri, sans-serif;">*This email has been automatically generated. Please do not reply*</p>""".format(emp_name),
        now=True,
        attachments=attachments
    )

@frappe.whitelist()
def get_application_date(employee):
    job_applicant = frappe.db.get_value('Employee',{'name':employee},['job_applicant'])
    if job_applicant:
        return frappe.db.get_value('Job Applicant',{'name':job_applicant},['date'])