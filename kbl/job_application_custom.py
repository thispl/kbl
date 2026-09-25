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
def applicant_creation(doc,method):
    # mail sent to applicant as acknowledgement once it is created in ERP
    candidate=doc.email_id
    cname=doc.applicant_name
    frappe.sendmail(
        recipients=candidate,
        cc='',  
        subject='Job Application Received',
        message="""
            <p style ="font-family: Calibri, sans-serif;">Dear {},<br>
            Thank You for Applying. We received your job application, it is currently under review.<br><br>
            Thanks & Regards,<br>
            HR Department,<br>
            KBL Services Ltd, Bengaluru<br><br>
            <b>*This email has been automatically generated. Please do not reply*</b></p>
        """.format(cname)
    )

