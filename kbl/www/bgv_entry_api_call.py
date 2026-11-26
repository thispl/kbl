from cgi import print_environ
import mysql.connector 
import requests,json
from datetime import date
from datetime import time,datetime
import frappe
from urllib.parse import urlencode
@frappe.whitelist()
def bgv_api(doc_id,jname):
    mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="Pa55w0rd@",
    database="_f5f73ab0f0fc7696"
    )

    mycursor = mydb.cursor(dictionary=True)
    query = "SELECT * FROM `tabJob Applicant` where email_id = %s"
    mycursor.execute(query, (doc_id,))  
    attlog = mycursor.fetchall()
    if attlog:
        for a in attlog:
            params = {'email': str(a['email_id']),'phone': str(a['phone_number']),'gender': str(a['gender']),'address': str(a['address_3']),'dob': str(a['date_of_birth']),'father': str(a['father_husband_name']),'name': str(a['applicant_name']),'regno': str(a['register_number']),'degree': str(a['degree']),'special': str(a['specialization']),'cname': str(a['college_name']),'uname': str(a['university_name']),'courseperiod': str(a['course_period']),'yearofpass': str(a['year_of_passed']),'degcert': str(a['puc_']),'degcert': str(a['graduation_']),'experience': str(a['work_experience']),'employer': str(a['employer_name']),'addandcont': str(a['address_and_contact']),'empcode': str(a['employee_code']),'emptype': str(a['employment_type']),'empperiod': str(a['period_of_employment']),'empdesig': str(a['previous_designation']),'ctcdrawn': str(a['ctc']),'appointment': str(a['appointment_letter']),'reason': str(a['reason_for_leaving']),'ref1': str(a['reference_name_1']),'cont1': str(a['contact_of_ref1']),'des1': str(a['designation_of_ref1']),'ref2': str(a['reference_name_2']),'cont2': str(a['contact_of_ref2']),'des2': str(a['designation_of_ref2']),'address1': str(a['address_']),'city': str(a['city']),'state': str(a['state_and_country']),'aadhar': str(a['aadhar_id']),'resume': str(a['resume_attachment'])}
            encoded_params=urlencode(params)
            url=f"https://erp.teamproit.com/api/method/teampro.www.kbl_bg_entry.new_kbl_bg?{encoded_params}"
            headers = { 'Content-Type': 'application/json','Authorization': 'token c5eb1c5be5fdab3:9fc720523f4212b'}
            response = requests.request('GET',url,headers=headers,verify=False)
            frappe.errprint(response.text)
            res = json.loads(response.text)
    bg_entry_kbl(jname)
    return "Ok"
           
import mysql.connector, requests, json, frappe
from urllib.parse import urlencode

@frappe.whitelist()
def bgv_api_new(doc_id, jname):
    frappe.log_error(message=f"Error : Checking",title=("BG Entry"))
    mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="Pa55w0rd@",
    database="_65cd8ba9423e26dc"
    )
    mycursor = mydb.cursor(dictionary=True)
    query = "SELECT * FROM `tabJob Applicant` where email_id = %s"
    mycursor.execute(query, (doc_id,))  
    attlog = mycursor.fetchall()
    if attlog:
        for a in attlog:
            params = {'email': (a['email_id'] or ""),'phone': (a['phone_number'] or ""),'gender': (a['gender'] or ""),'address': (a['address_3'] or ""),'dob': (a['date_of_birth'] or ""),'father': (a['father_husband_name'] or ""),'name': (a['applicant_name'] or ""),'regno': (a['register_number'] or ""),'degree': (a['degree'] or ""),'special': (a['specialization'] or ""),'cname': (a['college_name'] or ""),'uname': (a['university_name'] or ""),'courseperiod': (a['course_period'] or ""),'yearofpass': (a['year_of_passed'] or ""),'degcert': (a['graduation_'] or a['p_g_'] or a['puc_'] or a['sslc_mark_sheets'] or ""),'experience': (a['work_experience'] or ""),'employer': (a['employer_name'] or ""),'addandcont': (a['address_and_contact'] or ""),'empcode': (a['employee_code'] or ""),'emptype': (a['employment_type'] or ""),'empperiod': (a['period_of_employment'] or ""),'empdesig': (a['previous_designation'] or ""),'ctcdrawn': (a['ctc'] or ""),'appointment': (a['appointment_letter'] or ""),'reason': (a['reason_for_leaving'] or ""),'ref1': (a['reference_name_1'] or ""),'cont1': (a['contact_of_ref1'] or ""),'des1': (a['designation_of_ref1'] or ""),'ref2': (a['reference_name_2'] or ""),'cont2': (a['contact_of_ref2'] or ""),'des2': (a['designation_of_ref2'] or ""),'address1': (a['address_'] or ""),'city': (a['city'] or ""),'state': (a['state_and_country'] or ""),'aadhar': (a['aadhar_id'] or ""),'resume': (a['resume_attachment'] or "")}
            encoded_params=urlencode(params)
            url=f"https://erp.teamproit.com/api/method/teampro.www.kbl_bg_entry.new_kbl_bg?{encoded_params}"
            # headers = { 'Content-Type': 'application/json','Authorization': 'token daa4a43f429c844:3b0d3fbc3c5e4ce'}
            # headers = { 'Content-Type': 'application/json','Authorization': 'token daa4a43f429c844:10f7c9171d9b72d'}
            # headers = { 'Content-Type': 'application/json','Authorization': 'token 7c4cc198ba62978:9913d5d1302f7b2'}
            headers = { 'Content-Type': 'application/json','Authorization': 'token 3c11a69ff5a0e25:ad6a349bebd87b5'}
            response = requests.request('GET',url,headers=headers,verify=False)
            # frappe.errprint(response.text)
            res = json.loads(response.text)
            frappe.log_error(message=f"Error :{res}",title=("BG Entry"))
    bg_entry_kbl(jname)
    return "Ok"

@frappe.whitelist()
def bg_entry_kbl(name):
    frappe.errprint(name)
    doc=frappe.get_doc("Job Applicant",name)
    bg = frappe.new_doc("BG Entry Form")
    bg.employee_name=doc.applicant_name
    bg.address=doc.address_3
    bg.gender=doc.gender
    bg.date_of_birth=doc.date_of_birth
    bg.email_id=doc.email_id
    bg.fathers_name=doc.father_husband_name
    bg.contact_number=doc.phone_number
    bg.document_required=doc.resume_attachment
    bg.register_no_id_no=doc.register_number
    bg.college_name=doc.college_name
    bg.university_name=doc.university_name
    bg.degree=doc.degree
    bg.specialization=doc.specialization
    bg.course_period=doc.course_period
    bg.year_of_passed=doc.year_of_passed
    bg.education_document_required=doc.graduation_ or doc.p_g_ or doc.puc_ or doc.sslc_mark_sheets
    bg.experience=doc.work_experience
    bg.employment_check=doc.employer_name
    bg.address_and_contact_details=doc.address_and_contact
    bg.employee_code=doc.employee_code
    bg.employment_type=doc.employment_type
    bg.period_of_employment=doc.period_of_employment
    bg.designation=doc.previous_designation
    bg.ctc_drawn=doc.ctc
    bg.documents_required=doc.appointment_letter
    bg.data_32=doc.reason_for_leaving
    bg.data_33=doc.reference_name_1
    bg.data_34=doc.contact_of_ref1
    bg.data_35=doc.designation_of_ref1
    bg.reference_name_2=doc.reference_name_2
    bg.contact_2=doc.contact_of_ref2
    bg.designation_2=doc.designation_of_ref2
    bg.criminal_check_address=doc.address_
    bg.city=doc.city
    bg.state_and_country=doc.state_and_country
    bg.criminal_check_document_required=doc.aadhar_id
    bg.name_as_in_proof=doc.applicant_name
    bg.date_of_birth_as_in_proof=doc.date_of_birth
    bg.father_name_as_in_proof=doc.father_husband_name
    bg.scanned_document_required=doc.aadhar_id
    bg.insert()
    bg.save()
