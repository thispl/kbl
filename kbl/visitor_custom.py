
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
def visit_report(doc,method):
    # visit report will be sent as mail to sales manager
    data = '' 
    data += 'Dear Sir/Mam,<br>Kindly Check The Below Details For Visit Report <br><table class="table table-bordered" border="1">'
    data += '<tr><td>Visit Type</td><td>%s</td></tr>' % doc.visit_type
    data += '<tr><td>Type</td><td>%s</td></tr>' % doc.type
    data += '<tr><td>Visit To</td><td>%s</td></tr>' % doc.visit_to or doc.leadcustomer
    data += '<tr><td>Customer/Lead</td><td>%s</td></tr>' % doc.party or doc.person_name
    data += '<tr><td>Email</td><td>%s</td></tr>' % doc.email_address or doc.email_id
    data += '<tr><td>Address</td><td>%s</td></tr>' % doc.customer_address or doc.new_address
    data += '<tr><td>Status</td><td>%s</td></tr>' % doc.status_update
    data += '<tr><td>Next Action</td><td>%s</td></tr>' % doc.next_action
    data += '<tr><td>Next Follow Up By</td><td>%s</td></tr>' % doc.follow_up_owner
    data += '<tr><td>Next Follow Up On</td><td>%s</td></tr>' % doc.date_of_follow_up
    data += '<tr><td>Remarks</td><td>%s</td></tr>' % doc.remarks
    data += '<tr><td>Visit Address</td><td>%s</td></tr>' % doc.address
    data += '</table>'
    recipient = [email.strip() for email in doc.sales_manager_email.split(',')]

    frappe.sendmail(
        recipients=recipient,
        subject=('Visit Details'),
        header=('Visit Report'),
        message=data
    )

