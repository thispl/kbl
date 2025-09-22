# Copyright (c) 2025, TEAMPRO and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class CommonLetterFormat(Document):
	def on_submit(self):
		user_id = frappe.db.get_value('Employee',{'name':self.employee},['user_id'])
		branch_mail_id = frappe.db.get_value('Employee',{'name':self.employee},['branch_mail_id']) or ''
		reports_to = frappe.db.get_value('Employee',{'name':self.employee},['reports_to']) or ''
		reporting_manager = frappe.db.get_value('Employee',{'name':reports_to},['user_id']) or ''
		recipients = [user_id]
		ceo ='chandramoulibharadwaj@kblservices.in'
		cc = [reporting_manager, branch_mail_id,ceo]
		gender = frappe.db.get_value("Employee", {"name": self.employee}, "gender")
		if gender =='Female':
			salutation = 'Mam'
		else:
			salutation = 'Sir'
		recipients = [user_id] if user_id else []
		if recipients:
			frappe.sendmail(
				recipients=recipients,
				cc=cc,
				subject=self.subject,
				message=f"""<p>Dear {salutation},</p>
							<p>Kindly find the attached document of {self.provision} for your reference.</p>
							<br> Regards, <br> HR Department<br>KBL Services Ltd, Bengaluru""",
				now=True,
				attachments=[frappe.attach_print("Common Letter Format", self.name, file_name=self.name, print_format="Common Letter Format")]
			)
			frappe.msgprint("Email Successfully Sent")