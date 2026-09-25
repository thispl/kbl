# Copyright (c) 2024, TEAMPRO and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class TransferLetter(Document):
    def on_submit(self):
        emp_user_id = frappe.db.get_value('Employee',{'name':self.employee},'user_id')
        approvers =[self.cc_1,self.cc2,self.cc3,self.branch_mail_id]
        frappe.sendmail(
            # recipients='jothi.m@groupteampro.com',
            recipients = emp_user_id,
            cc=approvers, 
            subject="Transfer Letter",
            message="""<p style="font-family:Calibri, sans-serif;">Dear {},</p><br>
                <p style="font-family:Calibri, sans-serif;">Please find the attached transfer letter for information and records.<br><br><br>
                Kindly share your joining report through your reporting manager and signed transfer letter as a token of 
                acceptance to <a href ="#">hrops@kblservices.in</a>
                </p><br><br>
                <p style="font-family:Calibri, sans-serif;">Regards,<br> HR Department,<br> KBL Services Ltd, Bengaluru</p>
            """.format(self.employee_name),
            attachments=[frappe.attach_print("Transfer Letter", self.name,file_name="Transfer Letter Form ", print_format="Transfer Letter")]
           
        )
                        # <p>We are pleased to let you know that your contract has been renewed. Please find the attached Transfer letter for information and records. Kindly send us the signed renewal letter as a token of your acceptance and share it with us at hrops@kblservices.in.</p><br>

    
    # pass
