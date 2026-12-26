# Copyright (c) 2024, TEAMPRO and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class WarningLetter(Document):
    def after_insert(self):
        document = frappe.db.exists("Warning Letter",{"employee",self.employee})
        if not document:
            count = frappe.db.sql(""" SELECT COUNT(warning) AS count FROM `tabWarning Letter` WHERE employee=%s ORDER BY creation DESC """, (self.employee,), as_dict=True)
            if count:
                warning_count = count[0]['count'] + 1
                frappe.db.set_value("Warning Letter", self.name, "warning", warning_count)
    def on_submit(self):
        # warning_letter_mail(self.name,self.user_id,self.department_head,self.branch_mail_id)
        warning_letter_mail(self.name, self.user_id, self.branch_mail_id, self.issue_type)

# @frappe.whitelist()
# def warning_letter_mail(name,user_id,branch_mail_id, issue_type):
#     # if dep_id:
#     #     frappe.errprint(dep_id)  

#     recipients = [user_id]
#     # issue_type = issue_type
#     # cc = [dep_id, branch_mail_id] if branch_mail_id else [dep_id]
#     cc = ['hrops@kblservices.in','rajkumar@kblservices.in','vijay@kblservices.in ','kavithabemineni@kblservices.in']

#     frappe.sendmail(
#         recipients=recipients,
#         cc=cc,
#         # subject="Warning Letter",
#         subject= issue_type,
#         message="""<p style="font-family:Calibri, sans-serif;">Dear Sir/Madam,</p>
#                     <p style="font-family:Calibri, sans-serif;">Kindly find the attached document of Warning Letter for your reference.</p>
#                     <br><p style="font-family:Calibri, sans-serif;"> Regards, <br> HR Department<br>KBL Services Ltd, Bengaluru</p>""",
#         now=True,
#         attachments=[frappe.attach_print("Warning Letter",name, file_name=name, print_format="Warning Letter")]
#     )
#     return "Email Successfully Sent"
# # warning_letter_mail(name, user_id, dep_id=None,branch_mail_id)

@frappe.whitelist()
def warning_letter_mail(name, user_id, branch_mail_id, issue_type):
    doc = frappe.get_doc("Warning Letter", name)

    recipients = [user_id]
    cc = ['hrops@kblservices.in', 'rajkumar@kblservices.in', 'vijay@kblservices.in', 'kavithabemineni@kblservices.in']

    # Use the mail_content field from the form; fallback to a default if empty
    raw_content = doc.mail_content or "Kindly find the attached document of Warning Letter for your reference."
    body_content = frappe.utils.escape_html(raw_content).replace("\n", "<br>")

    message = f"""<p style="font-family:Calibri, sans-serif;">Dear Sir/Madam,</p>
                <p style="font-family:Calibri, sans-serif;">{body_content}</p>
                <br><p style="font-family:Calibri, sans-serif;"> Regards, <br> HR Department<br>KBL Services Ltd, Bengaluru</p>"""

    frappe.sendmail(
        recipients=recipients,
        cc=cc,
        subject=issue_type,
        message=message,
        doctype="Warning Letter",
        name=name,
        now=True,
        attachments=[frappe.attach_print("Warning Letter", name, file_name=name, print_format="Warning Letter")]
    )
    return "Email Successfully Sent"

@frappe.whitelist()
def new_occurrence_count(type,emp):
    frappe.errprint("hi")
    if frappe.db.exists("Warning Letter", {"employee":emp,"issue_type":type}):
        count = frappe.db.sql("""SELECT count(*) as count FROM `tabWarning Letter` WHERE employee = %s AND issue_type=%s ORDER BY creation DESC LIMIT 1""",(emp,type), as_dict=True)
        frappe.errprint(count[0]['count'])
        count = count[0]['count'] + 1
    else:
        count = 1
    return count
