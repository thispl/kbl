# Copyright (c) 2021, TEAMPRO and contributors
# For license information, please see license.txt
import frappe
from frappe.model.document import Document
from frappe.utils import cstr, add_days, date_diff, format_datetime
from datetime import datetime, time, timedelta
from hrms.hr.utils import get_holiday_list_for_employee

class AttendanceSummary(Document):
    pass

# @frappe.whitelist()
# def get_data(emp=None, from_date=None, to_date=None):
#     # Check if employee is not selected
#     if not emp:
#         return "<center><h2>Please select an employee</h2></center>"

#     # Calculate the number of days between from_date and to_date
#     no_of_days = date_diff(add_days(to_date, 1), from_date)
#     # Generate a list of dates from from_date to to_date
#     dates = [add_days(from_date, i) for i in range(0, no_of_days)]

#     # Get employee details from the database
#     emp_details = frappe.db.get_value('Employee', emp, ['employee_name', 'department'])
#     # Initialize the HTML table
#     data = "<table class='table table-bordered=1'>"
#     # Add a row with employee details
#     data += "<tr><td style='border: 1px solid black;background-color:#ffedcc'><b>ID</b></td><td style='border: 1px solid black;background-color:#ffedcc;'><b style='color:purple'>%s</b></td><td style='border: 1px solid black;background-color:#ffedcc;'><b>Name</b></td><td style='border: 1px solid black;background-color:#ffedcc;'><b style='color:purple'>%s</b></td><td style='border: 1px solid black;background-color:#ffedcc;'><b>Dept</b></td><td style='border: 1px solid black;background-color:#ffedcc;' colspan=2><b style='color:purple'>%s</b></td></tr>" % (emp, emp_details[0], emp_details[1])
#     # Add a row for date headers
#     data += "<tr><td style='border: 1px solid black;background-color:#ffedcc'><b>Date</b></td><td style='border: 1px solid black;background-color:#ffedcc;'><b>Day</b></td><td style='border: 1px solid black;background-color:#ffedcc;'><b>Working</b></td><td style='border: 1px solid black;background-color:#ffedcc;'><b>In Time</b></td><td style='border: 1px solid black;background-color:#ffedcc;'><b>Out Time</b></td><td style='border: 1px solid black;background-color:#ffedcc;'><b>Status</b></td></tr>"
    
#     # Loop through each date and fetch attendance data
#     for date in dates:
#         dt = datetime.strptime(date, '%Y-%m-%d')
#         d = dt.strftime('%d-%b')
#         day = dt.date().strftime('%a')
#         status, working_hours, in_time, out_time = get_attendance_data(emp, date)
#         data += "<tr><td style='border: 1px solid black;'>%s</td><td style='border: 1px solid black;'>%s</td><td style='border: 1px solid black;'>%s</td><td style='border: 1px solid black;'>%s</td><td style='border: 1px solid black;'>%s</td>" % (d, day, working_hours, in_time, out_time)
        
#         # Check if the status is 'Absent'
#         if status == 'Absent':
#             # Add HTML for the 'Absent' status
#             data += """<td style='border: 1px solid black;'>
#                 <table><tr>
#                 <td><b style='color:red'>%s</b></td>
#                 <td>
# 				<form action='/app/leave-application/new-leave-application-1'>
# 					<input type='hidden' name='employee' value='%s'>
# 					<input type='submit' value='Leave' />
# 				</form>
# 				</td>
#                 <td><button onclick="createAttendance('%s', '%s')">Present</button></td></tr></table>
#                 </td></tr>""" % (status,emp, emp, date)
#         else:
#             # Add HTML for other statuses
#             data += "<td style='border: 1px solid black;'><b style='color:green'>%s</b></td></tr>" % (status)
    
#     # Close the HTML table
#     data += "</table>"
#     return data


@frappe.whitelist()
def get_data(emp=None, from_date=None, to_date=None):
    # Check if employee is not selected
    if not emp:
        return "<center><h2>Please select an employee</h2></center>"

    # Calculate the number of days between from_date and to_date
    no_of_days = date_diff(add_days(to_date, 1), from_date)
    # Generate a list of dates from from_date to to_date
    dates = [add_days(from_date, i) for i in range(0, no_of_days)]

    # Get employee details from the database (added date_of_joining)
    emp_details = frappe.db.get_value(
        'Employee', emp, ['employee_name', 'department', 'date_of_joining']
    )
    employee_name, department, date_of_joining = emp_details

    # Normalize date_of_joining to a date object for comparison
    if date_of_joining and isinstance(date_of_joining, str):
        date_of_joining = datetime.strptime(date_of_joining, '%Y-%m-%d').date()

    # Initialize the HTML table
    data = "<table class='table table-bordered=1'>"
    data += "<tr><td style='border: 1px solid black;background-color:#ffedcc'><b>ID</b></td><td style='border: 1px solid black;background-color:#ffedcc;'><b style='color:purple'>%s</b></td><td style='border: 1px solid black;background-color:#ffedcc;'><b>Name</b></td><td style='border: 1px solid black;background-color:#ffedcc;'><b style='color:purple'>%s</b></td><td style='border: 1px solid black;background-color:#ffedcc;'><b>Dept</b></td><td style='border: 1px solid black;background-color:#ffedcc;' colspan=2><b style='color:purple'>%s</b></td></tr>" % (emp, employee_name, department)
    data += "<tr><td style='border: 1px solid black;background-color:#ffedcc'><b>Date</b></td><td style='border: 1px solid black;background-color:#ffedcc;'><b>Day</b></td><td style='border: 1px solid black;background-color:#ffedcc;'><b>Working</b></td><td style='border: 1px solid black;background-color:#ffedcc;'><b>In Time</b></td><td style='border: 1px solid black;background-color:#ffedcc;'><b>Out Time</b></td><td style='border: 1px solid black;background-color:#ffedcc;'><b>Status</b></td></tr>"

    # Loop through each date and fetch attendance data
    for date in dates:
        dt = datetime.strptime(date, '%Y-%m-%d')
        d = dt.strftime('%d-%b')
        day = dt.date().strftime('%a')

        # If this date is before the employee's date of joining, show blank/hyphen row
        if date_of_joining and dt.date() < date_of_joining:
            data += "<tr><td style='border: 1px solid black;'>%s</td><td style='border: 1px solid black;'>%s</td><td style='border: 1px solid black;'>-</td><td style='border: 1px solid black;'>-</td><td style='border: 1px solid black;'>-</td><td style='border: 1px solid black;'>-</td></tr>" % (d, day)
            continue

        status, working_hours, in_time, out_time = get_attendance_data(emp, date)
        data += "<tr><td style='border: 1px solid black;'>%s</td><td style='border: 1px solid black;'>%s</td><td style='border: 1px solid black;'>%s</td><td style='border: 1px solid black;'>%s</td><td style='border: 1px solid black;'>%s</td>" % (d, day, working_hours, in_time, out_time)

        if status == 'Absent':
            data += """<td style='border: 1px solid black;'>
                <table><tr>
                <td><b style='color:red'>%s</b></td>
                <td>
				<form action='/app/leave-application/new-leave-application-1'>
					<input type='hidden' name='employee' value='%s'>
					<input type='submit' value='Leave' />
				</form>
				</td>
                <td><button onclick="createAttendance('%s', '%s')">Present</button></td></tr></table>
                </td></tr>""" % (status, emp, emp, date)
        else:
            data += "<td style='border: 1px solid black;'><b style='color:green'>%s</b></td></tr>" % (status)

    data += "</table>"
    return data
    
# def get_attendance_data(employee, attendance_date):
#     status = 'Absent'
#     working_hours = in_time = out_time = 0
#     att = frappe.get_value('Attendance', {'employee': employee, 'attendance_date': attendance_date, 'workflow_state':['not in',("Rejected","Cancelled")]}, ['status', 'working_hours', 'in_time', 'out_time'])
#     if att:  
#         status = att[0]
#         working_hours = att[1] or 0
#         in_time = att[2] or 0
#         out_time = att[3] or 0
#         if status == "On Leave":
#             status = frappe.get_value('Attendance', {'employee': employee, 'attendance_date': attendance_date}, 'leave_type')

#     holiday_list = get_holiday_list_for_employee(employee)
#     holiday_type = check_holiday(attendance_date, holiday_list)
#     if holiday_type:
#         status = holiday_type
#     return status, working_hours, in_time, out_time

def get_attendance_data(employee, attendance_date):
    status = 'Absent'
    working_hours = in_time = out_time = 0

    att = frappe.get_value(
        'Attendance',
        {
            'employee': employee,
            'attendance_date': attendance_date,
            'workflow_state': ['not in', ("Rejected", "Cancelled")]
        },
        ['status', 'working_hours', 'in_time', 'out_time']
    )

    if att:
        status = att[0]
        working_hours = att[1] or 0
        in_time = att[2] or 0
        out_time = att[3] or 0

        if status == "On Leave":
            leave_type = frappe.get_value(
                'Attendance',
                {
                    'employee': employee,
                    'attendance_date': attendance_date
                },
                'leave_type'
            )
            return leave_type or "Leave", working_hours, in_time, out_time

    holiday_list = get_holiday_list_for_employee(employee)
    holiday_type = check_holiday(attendance_date, holiday_list)

    if holiday_type:
        return holiday_type, working_hours, in_time, out_time

    return status, working_hours, in_time, out_time

def check_holiday(date, holiday_list):
    holiday = frappe.db.sql("""SELECT `tabHoliday`.holiday_date, `tabHoliday`.weekly_off, `tabHoliday`.description 
        FROM `tabHoliday List` 
        LEFT JOIN `tabHoliday` ON `tabHoliday`.parent = `tabHoliday List`.name 
        WHERE `tabHoliday List`.name = '%s' AND holiday_date = '%s' """ % (holiday_list, date), as_dict=True)
    
    if holiday:
        if holiday[0].weekly_off == 1:
            return "Weekly Off"
        else:
            return "Holiday: " + holiday[0].description

# @frappe.whitelist()
# def create_attendance_record(employee, attendance_date):
# 	try:
# 		Late = 0
# 		mark_summary =1
# 		from datetime import datetime, timedelta
# 		emp_id = frappe.db.get_value("Employee", {'status': 'Active', "employee_number": employee}, ['name'])
# 		frappe.errprint(emp_id)
# 		emp = frappe.get_doc("Employee", emp_id)
# 		shift_type = frappe.db.get_value("Employee", {'name': emp_id}, ['shift_type'])
# 		etime = frappe.db.get_value("Shift Type", {"name": shift_type}, ['checkin_end_time'])
# 		ltime_str = frappe.db.get_value("Shift Type", {"name": shift_type}, ['checkin_late'])
# 		# taking shift start time from shift
# 		if ltime_str:
# 			if isinstance(ltime_str, timedelta):
# 				ltime_time = (datetime.min + ltime_str).time()
# 			else:
# 				ltime_time = datetime.strptime(ltime_str, '%H:%M:%S').time()
# 		# taking late entry start time from shift
# 		if etime:
# 			if isinstance(etime, timedelta):
# 				etime_time = (datetime.min + etime).time()
# 			else:
# 				etime_time = datetime.strptime(etime, '%H:%M:%S').time()
# 		attendance_date_obj = datetime.strptime(attendance_date, '%Y-%m-%d')
# 		formatted_date = attendance_date_obj.strftime('%d-%m-%Y')
# 		current_date = datetime.today().date()
# 		current_time = datetime.now().time()
# 		restriction=frappe.db.get_value("Employee", {'user_id': frappe.session.user}, ['no_restrictions'])
# 		# the below method is not applicable for employees id, when  no restriction is checked
# 		if restriction == 0:
# 			# the below conditions are applicable when employee have shift type in employee
# 			if shift_type:
				
# 				# previous days are not allowed to mark
# 				if attendance_date_obj.date() < current_date:
# 					return '<p style="color: red; font-weight: bold; letter-spacing: 1px;">Attendance cannot be marked for past dates</p>'
# 				# future days are not allowed to mark
# 				elif attendance_date_obj.date() > current_date:
# 					return '<p style="color: red; font-weight: bold; letter-spacing: 1px;">Attendance cannot be marked for Future dates</p>'
# 				# attendance noted as late, when time is one hour after shift start time
# 				elif attendance_date_obj.date() == current_date and etime_time <= current_time <= ltime_time:
# 					Late = 1
# 					mark_summary = 1
# 					if not frappe.db.exists("Attendance",{'employee': employee,'attendance_date': attendance_date,'workflow_state':['!=',"Rejected"],'docstauts':['!=',2]}):
# 						attendance = frappe.new_doc('Attendance')
# 						frappe.errprint("HI 1")
# 						attendance.employee = employee
# 						attendance.attendance_date = attendance_date
# 						attendance.late_entry = Late
# 						attendance.custom_marked_via_attendance_summary = mark_summary
# 						attendance.status = 'Present'
# 						attendance.docstatus = 0						
# 						attendance.insert()
# 						attendance.save()
# 						return '<p style="color: red; font-weight: bold; letter-spacing: 1px;">Attendance marked one hour after shift start timing will be marked as Late.</p>'		
# 			else:
# 				if emp.designation != 'Data Entry Operator':
# 					if attendance_date_obj.date() == datetime.today().date():
# 						# attendance after 10.30 will be noted as late
# 						if time(14, 00) <= datetime.now().time() <= time(11, 30):
# 							Late = 1
# 							mark_summary = 1
# 							if not frappe.db.exists("Attendance",{'employee': employee,'attendance_date': attendance_date,'workflow_state':['!=',"Rejected"],'docstauts':['!=',2]}):
# 								attendance = frappe.new_doc('Attendance')
# 								attendance.employee = employee
# 								attendance.attendance_date = attendance_date
# 								attendance.late_entry = Late
# 								attendance.status = 'Present'
# 								attendance.custom_marked_via_attendance_summary = mark_summary
# 								attendance.docstatus = 0						
# 								attendance.insert()
# 								attendance.save()
# 								# return '<p style="color: red; font-weight: bold; letter-spacing: 1px;">Attendance marked between 10.30AM and 11:59AM will be marked as Late.</p>'		
# 						# employees without shift are not allowed to mark after 12 pm
# 						# elif datetime.now().time() > time(14, 30):
# 						# 	return '<p style="color: red; font-weight: bold; letter-spacing: 1px;">Attendance cannot be marked after 11:59AM.</p>'
# 					elif attendance_date_obj.date() < datetime.today().date():
# 						return '<p style="color: red; font-weight: bold; letter-spacing: 1px;">Attendance cannot be marked for past dates</p>'
# 					# future days are not allowed to mark
# 					elif attendance_date_obj.date() > current_date:
# 						return '<p style="color: red; font-weight: bold; letter-spacing: 1px;">Attendance cannot be marked for Future dates</p>'
				
# 		if frappe.db.exists("Attendance",{'employee': employee,'attendance_date': attendance_date,'docstatus':('!=',2),'workflow_state':['!=',"Rejected"]}):
# 			return '<p style="color: red; font-weight: bold; letter-spacing: 1px;">Attendance Already Present</p>'
# 		else:
# 			if not frappe.db.exists("Attendance",{'employee': employee,'attendance_date': attendance_date,'docstatus':('!=',2),'workflow_state':['!=',"Rejected"]}):
# 				attendance = frappe.new_doc('Attendance')
# 				frappe.errprint("HI 2")
# 				attendance.employee = employee
# 				attendance.attendance_date = attendance_date
# 				attendance.late_entry = Late
# 				attendance.status = 'Present'
# 				attendance.custom_marked_via_attendance_summary = mark_summary
# 				attendance.docstatus = 0						
# 				attendance.insert()
# 				attendance.save()
# 				return '<p style="color: red; font-weight: bold; letter-spacing: 1px;">Attendance marked Successfully</p>'
# 		frappe.errprint('hello2')
# 		attendance_date_obj = datetime.strptime(attendance_date, '%Y-%m-%d')
# 		formatted_date = attendance_date_obj.strftime('%d-%m-%Y')
# 	except Exception as e:
# 		error_message = "Processing Attendance".format(str(e))
# 		return error_message
	


@frappe.whitelist()
def create_attendance_record(employee, attendance_date):
    try:
        attendance_date_obj = datetime.strptime(attendance_date, '%Y-%m-%d').date()
        current_datetime = datetime.now()
        current_date = current_datetime.date()
        current_time = current_datetime.time()
        
        late = 0
        mark_summary = 1

        emp_info = frappe.db.get_value("Employee", 
            {"employee_number": employee, "status": "Active"}, 
            ["name", "shift_type", "no_restrictions", "designation"], 
            as_dict=True
        )

        if not emp_info:
            return '<p style="color: red;">Active Employee not found.</p>'

        if attendance_date_obj > current_date:
            return '<p style="color: red; font-weight: bold;">Attendance cannot be marked for Future dates</p>'

        if not emp_info.no_restrictions and attendance_date_obj < current_date:
            return '<p style="color: red; font-weight: bold;">Attendance cannot be marked for past dates</p>'

        if frappe.db.exists("Attendance", {
            "employee": employee, 
            "attendance_date": attendance_date, 
            "docstatus": ["!=", 2], 
            "workflow_state": ["!=", "Rejected"]
        }):
            return '<p style="color: red; font-weight: bold;">Attendance Already Present</p>'

        warning_msg = ""
        if not emp_info.no_restrictions:
            if emp_info.shift_type:
                shift_data = frappe.db.get_value("Shift Type", emp_info.shift_type, ["checkin_end_time", "checkin_late"], as_dict=True)
                
                if shift_data:
                    def to_time(obj):
                        if isinstance(obj, timedelta):
                            return (datetime.min + obj).time()
                        if isinstance(obj, str):
                            return datetime.strptime(obj, '%H:%M:%S').time()
                        return obj

                    etime_time = to_time(shift_data.checkin_end_time)
                    ltime_time = to_time(shift_data.checkin_late)

                    # Mark late if current time is between start (etime) and late cutoff (ltime)
                    if etime_time and ltime_time:
                        if etime_time <= current_time <= ltime_time:
                            late = 1
                            warning_msg = "Attendance marked one hour after shift start timing will be marked as Late."
            
            else:
                # Logic for employees without a shift (excluding Data Entry Operators)
                if emp_info.designation != 'Data Entry Operator':
                    # Attendance after 10:30 AM is late (Example logic)
                    late_cutoff = time(10, 30)
                    if current_time >= late_cutoff:
                        late = 1
                        warning_msg = "Attendance marked after 10:30 AM is marked as Late."

        attendance = frappe.new_doc('Attendance')
        attendance.employee = employee
        attendance.attendance_date = attendance_date
        attendance.status = 'Present'
        attendance.late_entry = late
        attendance.custom_marked_via_attendance_summary = mark_summary
        attendance.docstatus = 0
        attendance.insert()
        
        if warning_msg:
            return f'<p style="color: orange; font-weight: bold;">{warning_msg}</p>'
        
        return '<p style="color: green; font-weight: bold;">Attendance marked Successfully</p>'

    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Attendance Creation Error")
        return f"Processing Error: {str(e)}"
