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
def job_offer_emails(doc,method):
    # appointment letter mail triggered when job offer is approved
    if doc.update_offer_date==1:
        frappe.sendmail(
            # recipients='pavithra.s@groupteampro.com',
            recipients=doc.applicant_email,
            cc=['hrops@kblservices.in','rajkumar@kblservices.in','vijay@kblservices.in ','kavithabemineni@kblservices.in',doc.branch_mail,doc.cc1,doc.cc2,doc.cc3,doc.cc4,doc.cc],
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
            cc=['hrops@kblservices.in','rajkumar@kblservices.in','vijay@kblservices.in ','kavithabemineni@kblservices.in',doc.branch_mail,doc.cc1,doc.cc2,doc.cc3,doc.cc4,doc.cc],
            subject="Job offer - KBL",
            message="""<p style ="font-family: Calibri, sans-serif;"><b>Dear {} ,</b></p>
                <p style ="font-family: Calibri, sans-serif;">Congratulations….<br>Please find the attached Job offer letter from KBL Services Ltd with updated branch location.
                
                <br><br>
                <br> Regards, <br>  HR Department, <br>KBL Services Ltd,Bengaluru</p>""".format(doc.applicant_name),
            
            attachments=[frappe.attach_print("Job Offer",doc.name,file_name="JobOffer", print_format="Branch updated job offer")]
        )
    else:
        if doc.offer_type == 'Back Office':
            attachment = frappe.attach_print(
                "Job Offer",
                doc.name,
                file_name=doc.applicant_name,
                print_format="Back Office"
            )
        else:
            attachment = frappe.attach_print(
                "Job Offer",
                doc.name,
                file_name=doc.applicant_name,
                print_format="FOS/CSA"
            )
        frappe.sendmail(
            recipients=doc.applicant_email,
            cc=['hrops@kblservices.in','rajkumar@kblservices.in','vijay@kblservices.in ','kavithabemineni@kblservices.in',doc.branch_mail,doc.cc1,doc.cc2,doc.cc3,doc.cc4,doc.cc],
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
    

@frappe.whitelist()
def job_offer_email_list(name,applicant_email,applicant_name,job_applicant,branch_mail,reports_to,first_cc,second_cc,third_cc,designation_name):
    # mail with post joining document attachments are will be triggered when job offer is approved
    if applicant_email:
        if designation_name == 'CASA Marketing Associate':
            # frappe.errprint("Attcahments")
            frappe.sendmail(
                recipients=applicant_email,
                cc=['hrops@kblservices.in',branch_mail],
                subject="Post Joining Documents",
                message="""<p style ="font-family: Calibri, sans-serif;">Dear Sir/Madam,</p>
                    <p style ="font-family: Calibri, sans-serif;">Kindly find the attached documents for your reference and fill the details present in the format by taking print to complete the joining formalities.
                    </p><br> <p style ="font-family: Calibri, sans-serif;">Do not revert to this mail, for any queries/updates pls drop a mail to hrops@kblservices.in<br> <br>Regards, <br>  HR Department, <br>KBL Services Ltd, Bengaluru</p>""",
                now=True,
                # attachments=[frappe.attach_print("Job Offer", name,
                #     file_name="Joining Report", print_format="Joining Report"),
                #     frappe.attach_print("Job Offer", name,
                #     file_name="Reporting Form", print_format="Reporting Form"),
                #     frappe.attach_print("Job Offer", name,
                #     file_name="Checklist", print_format="Checklist"),
                #     frappe.attach_print("Job Offer", name,
                #     file_name="Form F GTY", print_format="Form F GTY"),
                #     frappe.attach_print("Job Offer", name,
                #     file_name="Undertaking Form", print_format="Undertaking Form"),
                #     frappe.attach_print("Job Offer", name,
                #     file_name="Employee Joining Kit", print_format="Employee Joining Kit"),
                #     frappe.attach_print("Job Applicant", job_applicant,
                #     file_name="Code of Conduct",print_format="Code of Conduct"),
                #     frappe.attach_print("Job Applicant", job_applicant,
                #     file_name="Code of Conduct Acknowledgement",print_format="Code of Conduct Acknowledgement"),
                #     frappe.attach_print("Job Applicant", job_applicant,
                #     file_name="Attendance Register",print_format="Attendance Register"),
                #     frappe.attach_print("Job Applicant", job_applicant,
                #     file_name="ID Card Request",print_format="ID Card Request"),
                #     frappe.attach_print("Job Applicant", job_applicant,
                #     file_name="Gratuity Policy",print_format="Gratuity Policy"),
                #     frappe.attach_print("Job Offer", name,
                #     file_name="Employee  ESI & PF",print_format="Employee  ESI & PF"),
                #     frappe.attach_print("Job Offer", name,
                #     file_name="Form 11",print_format="Form 11"),
                #     frappe.attach_print("Job Offer", name,
                #     file_name="PF Form",print_format="PF Form")]

                attachments=[frappe.attach_print("Job Offer", name,
                    file_name="Joining Report", print_format="Joining Report"),
                    frappe.attach_print("Job Offer", name,file_name="Form F GTY", print_format="Form F GTY"),
                    frappe.attach_print("Job Offer", name,file_name="Undertaking Form", print_format="Undertaking Form"),
                    frappe.attach_print("Job Offer", name,file_name="Employee Joining Kit", print_format="Employee Joining Kit"),
                    frappe.attach_print("Job Applicant", job_applicant,file_name="Code of Conduct",print_format="Code of Conduct"),
                    frappe.attach_print("Job Applicant", job_applicant,file_name="Code of Conduct Acknowledgement",print_format="Code of Conduct Acknowledgement"),
                    frappe.attach_print("Job Applicant", job_applicant,file_name="ID Card Request",print_format="ID Card Request"),
                    frappe.attach_print("Job Applicant", job_applicant,file_name="Gratuity Policy",print_format="Gratuity Policy"),
                    frappe.attach_print("Job Offer", name,file_name="Form 11",print_format="Form 11"),
                    frappe.attach_print("Job Offer", name,file_name="PF Form",print_format="PF Form"),
                    frappe.attach_print("Job Offer", name,file_name="Form 1 Payment of Wages Declaration", print_format="Form 1 Payment of Wages Declaration"),
                    frappe.attach_print("Job Offer", name,file_name="NDA Final", print_format="NDA Final"),
                    # frappe.attach_print("Job Applicant", name,file_name="ID Acknowledgement", print_format="ID Acknowledgement"),
                    frappe.attach_print("Job Applicant", job_applicant, file_name="ID Acknowledgement", print_format="ID Acknowledgement"),
                    frappe.attach_print("Job Offer", name,file_name="PF Form -II Revised", print_format="PF Form -II Revised"),
                    frappe.attach_print("Job Applicant", job_applicant,file_name="PF Opt Out Declaration", print_format="PF Opt Out Declaration"),
                    ]
            )
            # frappe.attach_print("Job Offer", name,
            #         file_name="PF Opt Out Declaration",print_format="PF Opt Out Declaration")
            # frappe.attach_print("Job Offer", name,
                    # file_name="Form 11", print_format="Form 11")
        else:
            frappe.sendmail(
                # delayed=1,
                # recipients = 'jothi.m@groupteampro.com',
                recipients=applicant_email,
                cc=['hrops@kblservices.in',branch_mail],
                subject="Post Joining Documents",
                message="""<p style ="font-family: Calibri, sans-serif;">Dear Sir/Madam,</p>
                    <p style ="font-family: Calibri, sans-serif;">Kindly find the attached documents for your reference and fill the details present in the format by taking print to complete the joining formalities.
                    </p><br><p style ="font-family: Calibri, sans-serif;">Do not revert to this mail, for any queries/updates pls drop a mail to hrops@kblservices.in<br><br> Regards, <br>  HR Department, <br>KBL Services Ltd, Bengaluru</p>""",
                now=True,
                attachments=[frappe.attach_print("Job Offer", name,
                    file_name="Joining Report", print_format="Joining Report"),
                    # frappe.attach_print("Job Offer", name,
                    # file_name="Reporting Form", print_format="Reporting Form"),
                    # frappe.attach_print("Job Offer", name,
                    # file_name="Checklist", print_format="Checklist"),
                    frappe.attach_print("Job Offer", name,file_name="Form F GTY", print_format="Form F GTY"),
                    frappe.attach_print("Job Offer", name,file_name="Undertaking Form", print_format="Undertaking Form"),
                    frappe.attach_print("Job Offer", name,file_name="Employee Joining Kit", print_format="Employee Joining Kit"),
                    frappe.attach_print("Job Applicant", job_applicant,file_name="Code of Conduct",print_format="Code of Conduct"),
                    frappe.attach_print("Job Applicant", job_applicant,file_name="Code of Conduct Acknowledgement",print_format="Code of Conduct Acknowledgement"),
                    # frappe.attach_print("Job Applicant", job_applicant,
                    # file_name="Attendance Register",print_format="Attendance Register"),
                    frappe.attach_print("Job Applicant", job_applicant,file_name="ID Card Request",print_format="ID Card Request"),
                    frappe.attach_print("Job Applicant", job_applicant,file_name="Gratuity Policy",print_format="Gratuity Policy"),
                    # frappe.attach_print("Job Offer", name,
                    # file_name="Employee  ESI & PF",print_format="Employee  ESI & PF"),
                    frappe.attach_print("Job Offer", name,file_name="Form 11",print_format="Form 11"),
                    frappe.attach_print("Job Offer", name,file_name="PF Form",print_format="PF Form"),
                    frappe.attach_print("Job Offer", name,file_name="Form 1 Payment of Wages Declaration", print_format="Form 1 Payment of Wages Declaration"),
                    frappe.attach_print("Job Offer", name,file_name="NDA Final", print_format="NDA Final"),
                    # frappe.attach_print("Job Applicant", name,file_name="ID Acknowledgement", print_format="ID Acknowledgement"),
                    frappe.attach_print("Job Applicant", job_applicant, file_name="ID Acknowledgement", print_format="ID Acknowledgement"),
                    frappe.attach_print("Job Offer", name,file_name="PF Form -II Revised", print_format="PF Form -II Revised"),
                    frappe.attach_print("Job Applicant", job_applicant,file_name="PF Opt Out Declaration", print_format="PF Opt Out Declaration"),
                    ]
            )
    # frappe.attach_print("Job Offer", name,
    #                 file_name="Form 11", print_format="Form 11"),
     


@frappe.whitelist()
def joboffer_mail(doc,method):
    if doc.update_branch==0 and doc.update_offer_date==0:
        frappe.enqueue(
            job_offer_email_list, 
            queue="long",
            timeout=36000,
            is_async=True, 
            now=False, 
            job_name='Job Offer',
            enqueue_after_commit=False,
            name=doc.name,
            branch_mail=doc.branch_mail,
            reports_to=doc.reports_to,
            applicant_email=doc.applicant_email,
            applicant_name=doc.applicant_name,
            job_applicant=doc.job_applicant,
            first_cc=doc.cc1,
            second_cc=doc.cc2,
            third_cc=doc.cc3,
            designation_name = doc.designation,
        )

@frappe.whitelist()
def attachments_applicant(doc,method):
    # method that bring the attachments from the job applicant and set it in job offer
    name=doc.name
    applicant=doc.job_applicant
    applicant=frappe.get_doc("Job Applicant",applicant)
    doc=frappe.get_doc("Job Offer",name)
    doc.pan_card=applicant.pan
    doc.driving_license=applicant.driving_license_
    doc.photo_attachment=applicant.image
    doc.signature=applicant.upload_your_signature
    doc.permanent_address_proof=applicant.permanent
    doc.present_address_proof=applicant.present_proof
    doc.sslc_marksheet=applicant.sslc_mark_sheets
    doc.marksheet=applicant.puc_
    doc.graduation_marksheet=applicant.graduation_
    doc.pg_marksheet=applicant.p_g_
    doc.previous_appointment_letter=applicant.appointment_letter
    doc.relieving_letter=applicant.reliving_letter
    doc.aadhar_=applicant.aadhar_id
    doc.father_photo=applicant.father_photo
    doc.mother_photo=applicant.mother_photo
    doc.save()


@frappe.whitelist()
def job_opening_rename(doc,method):
    # job opening will be renamed as same as it's job title after it is created
    frappe.rename_doc("Job Opening",doc.name,doc.job_title,force=1)


@frappe.whitelist()
def validate_applicant_ceo_approval(doc,method):
    # block Job Offer CEO approval until the linked Job Applicant is approved by CEO
    if doc.workflow_state == "Approved by CEO" and doc.job_applicant:
        applicant_state = frappe.db.get_value("Job Applicant",doc.job_applicant,"workflow_state")
        if applicant_state != "Approved by CEO":
            frappe.throw(
                _("Job Applicant {0} is not approved by CEO (current state: {1}). Job Offer cannot be approved.").format(
                    frappe.bold(doc.job_applicant),frappe.bold(applicant_state or "-")
                ),
                title=_("Approval Restricted"),
            )
