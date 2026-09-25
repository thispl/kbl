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
def contract_end_mail():
    # reminder for contract end will be sent from 30 days prior
    start_date = nowdate()
    end_date = add_days(nowdate(), 30)
    count = 0
    hr_users = frappe.get_all("User", {"role": ('in', ["HR User", "HR Manager"]), "enabled": 1}, ["email"])
    hr_user_emails = [user["email"] for user in hr_users]  
    data = ""
    data += '<table border="1" width="100%" style="border-collapse: collapse;text-align: center;" ><tr style="background-color: #be83d4;color:white;"><b><td width="5%">S.NO</td><td width="10%">EMP ID</td><td width="20%">EMPLOYEE NAME</td><td width="20%">DEPARTMENT</td><td width="20%">DESIGNATION</td><td width="20%">CONTRACT END DATE</td><td width="5%">DAYS LEFT</td></b></tr>'
    
    exp_employees = frappe.db.sql("""
        SELECT name, employee_name, designation, department, contract_end_date 
        FROM `tabEmployee` 
        WHERE contract_end_date BETWEEN %s AND %s
        AND status = 'Active'                     
    """, (start_date, end_date), as_dict=True)
    
    hod_mail = []
    
    for emp in exp_employees:
        count += 1
        hod = frappe.db.get_value("Employee", {"name": emp.name}, "reports_to")
        hod_email = frappe.db.get_value("Employee", {"name": hod}, "user_id")
        if hod_email:
            hod_mail.append(hod_email)
        remaining_days = date_diff(emp.contract_end_date, start_date)
        data += '<tr><td>%s</td><td style="text-align: left;">%s</td><td style="text-align: left;">%s</td><td style="text-align: left;">%s</td><td style="text-align: left;">%s</td><td style="text-align: left;">%s</td><td>%s</td></tr>' % (count, emp.name, emp.employee_name, emp.designation, emp.department, emp.contract_end_date or ' ', remaining_days)
    
    data += '</table>'
    
    frappe.sendmail(
        recipients=['hrops@kblservices.in'],
        # cc=hod_mail,  
        subject='Contract End Details - {}'.format(nowdate()),
        message="""
            <p style ="font-family: Calibri, sans-serif;">Dear Sir/Madam,<br>
            Please find the below list of employees due for contract renewal:<br>
            {} <br>
            Thanks & Regards,<br>
            HR Department,<br>
            KBL Services Ltd, Bengaluru<br>
            *This email has been automatically generated. Please do not reply*</p>
        """.format(data)
    )



@frappe.whitelist()
def contract_renewal_alert_notify():
    # reminder mail about contract end date with line managers in the cc
    start_date = nowdate()
    end_date = add_days(nowdate(),30)
    exp_employees = frappe.db.sql("""
        SELECT name, employee_name, designation, contract_end_date
        FROM `tabEmployee` 
        WHERE contract_end_date BETWEEN %s AND %s
        AND status = 'Active'
    """, (start_date, end_date), as_dict=True)
    for emp in exp_employees: 
        approvers = []
        # hod = frappe.db.get_value("Employee", {"name": emp.name}, ["reports_to"])
        # hod_mail = frappe.db.get_value("Employee", {"name": hod}, ["user_id"]) if hod else None
        emp_mail = frappe.db.get_value("Employee", {"name": emp.name}, ["user_id"])
        # hod_name = frappe.db.get_value("Employee", {"name": hod}, ["employee_name"]) 
        # lm1 = frappe.db.get_value("Employee", {"name": emp.name}, ["line_manager_1"]) 
        # lm2 = frappe.db.get_value("Employee", {"name": emp.name}, ["line_manager_2"]) 
        # line_manager_1 = frappe.db.get_value('Employee',{'name':lm1},'user_id') if lm1 else None
        # line_manager_2 = frappe.db.get_value('Employee',{'name':lm2},'user_id') if lm2 else None
        # if line_manager_1:
        #     approvers.append(line_manager_1)
        # if hod_mail:
        #     approvers.append(hod_mail)
        # if line_manager_2:
        #     approvers.append(line_manager_2)
        # print (hod)
        frappe.sendmail(
                recipients=emp_mail,
                # cc=hod_mail if hod_mail else [], 
                cc = ['hrops@kblservices.in'], 
                subject='Contract Ending Reminder',
                message="""
                    <p style ="font-family: Calibri, sans-serif;"><b>Dear {}</b></p><br><br>
                    <p style ="font-family: Calibri, sans-serif;">With reference to your contractual term ending at KBL Services Ltd as {}, 
                    we would like to inform you that your contract will be ending as on {}
                    <br>
                    <br>
                    We would be pleased to hear your willingness to continue your services with us. Otherwise, kindly do write to us to hrops@kblservices.in regarding the same so that we can proceed with further formalities.
                    </p><br>
                    <p style ="font-family: Calibri, sans-serif;">Thanks & Regards,<br>
                    HR Department,<br>
                    KBL Services Ltd, Bengaluru<br>
                    *This email has been automatically generated. Please do not reply*</p>
                """.format(emp.employee_name,emp.designation,emp.contract_end_date)
            )
