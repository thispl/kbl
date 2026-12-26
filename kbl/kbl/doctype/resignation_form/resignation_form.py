# Copyright (c) 2024, TEAMPRO and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class ResignationForm(Document):
	def after_insert(self):
		self.relieving_form_mail()
		self.relieving_form_hod()
	def on_submit(self):
		# self.relieving_form_approval()
		# inside the on_submit method
		if self.eligible_for_relieving_support == 1:
			relieving_letter_mail(self.name, self.user_id, self.branch_mail, self.employee_name)		
		self.update_status_left()
	
	def update_status_left(self):
		# once approved employee is marked as left
		frappe.db.set_value("Employee",self.name,"status","Left")
	def relieving_form_mail(self):
		# mail sent to employee as acknowledgement ,when resignation form is created and inform employee to apply for no due .
		hod=frappe.db.get_value("Employee",{"name":self.reports_to},['user_id'])
		frappe.sendmail(
					recipients=self.user_id,
					cc='',
					doctype="Resignation Form",
					name=self.name,
					subject='Acceptance of Resignation',
					message="""
						<p style="font-family:Calibri, sans-serif;"><b>Dear {},</b><br><br>
						We hope this email finds you well.<br><br>
						With reference to your resignation applied on portal, we regret to leave that you have chosen to resign.<br><br>
						Further formalities will be communicated to you from HR Department.<br><br>
						If you have any outstanding tasks or pending handovers, please ensure they are completed before your last working day.<br><br><br>
						Best regards,  <br>
						HR Department, <br>
						KBL Services Ltd, Bengaluru<br><br>

						
						*This email has been automatically generated. Please do not reply*</p>
					""".format(self.employee_name)
					
				)
		
	def relieving_form_hod(self):
		# mail sent to employee's reporting person regarding the resignation
		hod = frappe.db.get_value("Employee", {"name": self.reports_to}, 'user_id')
		if hod:
			message = """
				<p style="font-family:Calibri, sans-serif;"><b>Dear Sir/ Madam,</b><br><br>
				Hope this email finds you well.<br><br>
				This is a resignation alert from {employee_name} - {employee_id}. We would like to inform you that your reportee has resigned for the post of {designation}<br><br><br>
				Requesting your approval to proceed further with the formalities<br><br>
				Thanks & regards, <br>
				HR Department, <br>
				KBL Services Ltd, Bengaluru<br><br>
				*This email has been automatically generated. Please do not reply*</p>
			""".format(hod_email=hod, employee_name=self.employee_name, employee_id=self.employee,designation=self.designation)
			frappe.sendmail(
				recipients=[hod],
				cc='',
				doctype="Resignation Form",
				name=self.name,
				subject='Resignation Alert',
				message=message
			)
        

# method update the relieving date and other details, when resignation form is approved
@frappe.whitelist()
def update_relieving_date(date,employee,resignation_letter_date):
    frappe.db.set_value("Employee",employee,"relieving_date",date)
    frappe.db.set_value("Employee",employee,"exit_type","Resigned")
    frappe.db.set_value("Employee",employee,"resignation_letter_date",resignation_letter_date)

# @frappe.whitelist()
# def relieving_form_approval(name,employee_name,user_id,branch_mail):
# 		# mail alert is sent after resignation form got approved along with resignation letter
# 	frappe.sendmail(
		
# 				recipients=user_id,
# 				cc='',  
# 				subject='Approval of Resignation and Exit Checklist ',
# 				message="""
# 					1234@Kbl
# 					<p style="font-family:Calibri, sans-serif;"><b>Dear {},</b><br><br>
# 					Find the attached resignation letter for your reference <br><br>
# 					We would like to inform you that your resignation has been accepted. <br><br>
# 					As part of the exit process, please ensure that the following items are completed: <br><br>
# 					<b>Office Note:</b> A formal office note has been prepared documenting your resignation. <br><br>
# 					<b>No Objection Certificate (NOC):</b> The NOC has been prepared, indicating no objection to your departure from the company.<br><br> 
# 					<b>Exit Interview Checklist:</b> The exit interview need to be completed to gather feedback and insights from your experience with us. <br><br> 
# 					We wish you the best of luck in your future endeavours. <br>
					
# 					Thanks & Regards,<br>
# 					HR Department,<br>
# 					KBL Services Ltd, Bengaluru<br>
# 					*This email has been automatically generated. Please do not reply*</p>
# 				""".format(employee_name),
# 		attachments=[frappe.attach_print("Resignation Form", name,file_name="Resignation Letter", print_format="Resignation")]
# 			)
	
# relieving_letter_mail(name, user_id, branch_mail, employee_name)

@frappe.whitelist()
def relieving_letter_mail(name,user_id,branch_mail,employee_name):
	# mail alert sent to employee, when form is approved along with relieving letter
	frappe.sendmail(
				recipients=user_id,
				cc=branch_mail,
				doctype="Resignation Form",
				name=name,
				subject='Relieving Letter ',
				message="""
					<p style="font-family:Calibri, sans-serif;"><b>Dear {},</b><br><br>
					Please find the attached relieving letter for information & records.<br><br>
					Please be informed that, you will continue your obligations under the Banking Secrecy Provisions to keep confidential, all the data in respect of the Bank’s business which have come to your knowledge, while in the services of the company.<br><br>
					We wish you all the best for your future.<br><br>
					Thanks & Regards,<br>
					HR Department<br>
					KBL Services Ltd, Bengaluru<br>
					*This email has been automatically generated. Please do not reply*</p>
				""".format(employee_name),
		attachments=[frappe.attach_print("Resignation Form",name,file_name="Relieving Letter", print_format="Relieving Letter")]
			)



