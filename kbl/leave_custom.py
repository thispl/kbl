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


# @frappe.whitelist()
# def create_privilege_and_sick_leave_1():
#     current_date = date.today()
#     day = current_date.day
#     month = current_date.month
#     last_day = calendar.monthrange(current_date.year, month)[1]

#     if day == last_day:
#         emp = frappe.db.sql("""
#             SELECT name, employee_name, date_of_joining, custom_max_pl_allowed
#             FROM `tabEmployee` 
#             WHERE 
#                 DAY(date_of_joining) = DAY(LAST_DAY(date_of_joining))
#                 AND status = 'Active'
#         """)
#     else:
#         emp = frappe.db.sql("""
#             SELECT name, employee_name, date_of_joining, custom_max_pl_allowed
#             FROM `tabEmployee` 
#             WHERE 
#                 DAY(date_of_joining) = %(day)s 
#                 AND status = 'Active'
#         """, {'day': day})
#     # if day == last_day:
#     #     emp = frappe.db.sql("""
#     #         SELECT name, employee_name, date_of_joining, custom_max_pl_allowed
#     #         FROM `tabEmployee` 
#     #         WHERE 
#     #             name = '65478'
#     #             AND status = 'Active'
#     #     """)
#     # else:
#     #     emp = frappe.db.sql("""
#     #         SELECT name, employee_name, date_of_joining, custom_max_pl_allowed
#     #         FROM `tabEmployee` 
#     #         WHERE 
#     #             name = '65478'
#     #             AND status = 'Active'
#     #     """)

#     for e in emp:
#         employee = e[0]
#         from_date = e[2]
#         custom_max_pl_allowed = e[3]
#         print(employee)
#         # ✅ NEW LOGIC (31 March)
#         # Financial Year Logic (April → March)
#         if current_date.month >= 4:
#             from_date = date(current_date.year, 4, 1)
#             to_date = date(current_date.year + 1, 3, 31)
#         else:
#             from_date = date(current_date.year - 1, 4, 1)
#             to_date = date(current_date.year, 3, 31)
#         print(from_date)
#         print(to_date)
#         # ================= PL =================
#         if frappe.db.exists("Leave Allocation", {
#             "employee": employee,
#             "leave_type": "Privilege Leave",
#             "to_date": ('<=', to_date),
#             "docstatus": 1
#         }):
#             latest_document = frappe.get_all(
#                 "Leave Allocation",
#                 filters={
#                     "employee": employee,
#                     "leave_type": "Privilege Leave",
#                     "to_date": ("<=", to_date),
#                     "docstatus": 1,
#                 },
#                 order_by="to_date desc",
#                 limit_page_length=1
#             )
#             la = frappe.get_doc("Leave Allocation", latest_document[0].name)

#             if custom_max_pl_allowed == 1:
#                 allocated_leave_balance = 1.5
#             else:
#                 if la.new_leaves_allocated < 18:
#                     allocated_leave_balance = min(1.5, 18 - la.new_leaves_allocated)
#                 else:
#                     allocated_leave_balance = 0

#             if allocated_leave_balance > 0:
#                 la.new_leaves_allocated += allocated_leave_balance
#                 la.total_leaves_allocated += allocated_leave_balance
#                 la.save(ignore_permissions=True)

#         else:
#             la = frappe.new_doc("Leave Allocation")
#             la.employee = employee
#             la.leave_type = "Privilege Leave"
#             la.new_leaves_allocated = 1.5
#             la.from_date = current_date
#             la.to_date = to_date
#             la.carry_forward = 1
#             la.save(ignore_permissions=True)
#             la.submit()

#         # ================= SL =================
#         if frappe.db.exists("Leave Allocation", {
#             "employee": employee,
#             "leave_type": "Sick Leave",
#             "to_date": ('<=', to_date),
#             "docstatus": 1
#         }):
#             latest_document = frappe.get_all(
#                 "Leave Allocation",
#                 filters={
#                     "employee": employee,
#                     "leave_type": "Sick Leave",
#                     "to_date": ("<=", to_date),
#                     "docstatus": 1,
#                 },
#                 order_by="to_date desc",
#                 limit_page_length=1
#             )
#             la = frappe.get_doc("Leave Allocation", latest_document[0].name)

#             if la.new_leaves_allocated < 7:
#                 allocated_leave_balance = min(1, 7 - la.new_leaves_allocated)
#                 la.new_leaves_allocated += allocated_leave_balance
#                 la.total_leaves_allocated += allocated_leave_balance
#                 la.save(ignore_permissions=True)

#         else:
#             la = frappe.new_doc("Leave Allocation")
#             la.employee = employee
#             la.leave_type = "Sick Leave"
#             la.new_leaves_allocated = 1
#             la.from_date = current_date
#             la.to_date = to_date
#             la.save(ignore_permissions=True)
#             la.submit()


@frappe.whitelist()
def create_privilege_and_sick_leave_1():
    from frappe.utils import add_months

    current_date = date.today()
    day = current_date.day
    month = current_date.month
    last_day = calendar.monthrange(current_date.year, month)[1]

    if day == last_day:
        # On month-end, process everyone whose accrual day is today or does not
        # exist this month (e.g. DOJ day 30 on Sep-30, DOJ day 29/30/31 in Feb)
        emp = frappe.db.sql("""
            SELECT name, employee_name, date_of_joining, custom_max_pl_allowed
            FROM `tabEmployee`
            WHERE
                DAY(date_of_joining) >= %(day)s
                AND status = 'Active'
        """, {'day': day})
    else:
        emp = frappe.db.sql("""
            SELECT name, employee_name, date_of_joining, custom_max_pl_allowed
            FROM `tabEmployee` 
            WHERE 
                DAY(date_of_joining) = %(day)s 
                AND status = 'Active'
        """, {'day': day})

    # if day == last_day:
    #     emp = frappe.db.sql("""
    #         SELECT name, employee_name, date_of_joining, custom_max_pl_allowed
    #         FROM `tabEmployee` 
    #         WHERE 
    #             name = 'KSL2234'
    #             AND status = 'Active'
    #     """)
    # else:
    #     emp = frappe.db.sql("""
    #         SELECT name, employee_name, date_of_joining, custom_max_pl_allowed
    #         FROM `tabEmployee` 
    #         WHERE 
    #             name = 'KSL2234'
    #             AND status = 'Active'
    #     """)

    for e in emp:
        employee = e[0]
        doj = e[2]
        custom_max_pl_allowed = e[3]

        doj_plus_one = add_months(doj, 1)
        doj_plus_six = add_months(doj, 6)

        to_date = date(current_date.year, 12, 31)

        # print(employee)
        # print(doj_plus_six)
        # # ================= PL (6 MONTHS) =================
        # # if current_date == doj_plus_six:
        # if current_date >= doj_plus_six and current_date.day == doj.day:

        #     from_date = doj_plus_six  

        print(employee)
        print(doj_plus_six)

        policy_date = date(2026, 4, 1)

        # Day of month this employee accrues on (month-end if DOJ day
        # does not exist in the current month, e.g. DOJ 31st in September)
        due_day = min(doj.day, last_day)

        # ================= PL =================
        if (
            (doj < policy_date)
            or
            (doj >= policy_date and current_date >= doj_plus_six and current_date.day == due_day)
        ):

            # Old employees -> allocation starts from 01-Apr-2026
            if doj < policy_date:
                from_date = date(2026, 4, 1)
            else:
                # New employees -> allocation starts after completing 6 months
                from_date = doj_plus_six

            print("PL:")
            print(from_date)
            print(to_date)

            if frappe.db.exists("Leave Allocation", {
                "employee": employee,
                "leave_type": "Privilege Leave",
                "to_date": ('<=', to_date),
                "docstatus": 1
            }):
                latest_document = frappe.get_all(
                    "Leave Allocation",
                    filters={
                        "employee": employee,
                        "leave_type": "Privilege Leave",
                        "to_date": ("<=", to_date),
                        "docstatus": 1,
                    },
                    order_by="to_date desc",
                    limit_page_length=1
                )
                la = frappe.get_doc("Leave Allocation", latest_document[0].name)

                if custom_max_pl_allowed == 1:
                    allocated_leave_balance = 1.5
                else:
                    if la.new_leaves_allocated < 18:
                        allocated_leave_balance = min(1.5, 18 - la.new_leaves_allocated)
                    else:
                        allocated_leave_balance = 0

                if allocated_leave_balance > 0:
                    la.new_leaves_allocated += allocated_leave_balance
                    la.total_leaves_allocated += allocated_leave_balance
                    la.save(ignore_permissions=True)

            else:
                la = frappe.new_doc("Leave Allocation")
                la.employee = employee
                la.leave_type = "Privilege Leave"
                la.new_leaves_allocated = 1.5
                la.from_date = from_date   
                la.to_date = to_date
                la.carry_forward = 1
                la.save(ignore_permissions=True)
                la.submit()

        # ================= SL (1 MONTH) =================
        # if current_date == doj_plus_one:
        if current_date >= doj_plus_one and current_date.day == due_day:

            from_date = doj_plus_one
            print("SL:")
            print(from_date)
            print(to_date)

            if frappe.db.exists("Leave Allocation", {
                "employee": employee,
                "leave_type": "Sick Leave",
                "to_date": ('<=', to_date),
                "docstatus": 1
            }):
                latest_document = frappe.get_all(
                    "Leave Allocation",
                    filters={
                        "employee": employee,
                        "leave_type": "Sick Leave",
                        "to_date": ("<=", to_date),
                        "docstatus": 1,
                    },
                    order_by="to_date desc",
                    limit_page_length=1
                )
                la = frappe.get_doc("Leave Allocation", latest_document[0].name)

                if la.new_leaves_allocated < 7:
                    allocated_leave_balance = min(1, 7 - la.new_leaves_allocated)
                    la.new_leaves_allocated += allocated_leave_balance
                    la.total_leaves_allocated += allocated_leave_balance
                    la.save(ignore_permissions=True)

            else:
                la = frappe.new_doc("Leave Allocation")
                la.employee = employee
                la.leave_type = "Sick Leave"
                la.new_leaves_allocated = 1
                la.from_date = from_date 
                la.to_date = to_date
                la.save(ignore_permissions=True)
                la.submit()


from frappe.utils import now_datetime
from hrms.hr.doctype.leave_allocation.leave_allocation import OverlapError

def check_overlap(leave_allocation, check_date):
    # Your implementation here
    pass


@frappe.whitelist()
def reconcile_missed_leave_accruals(dry_run=1, employee_id=None):
    """
    Backfill PL/SL accruals skipped on month-end dates by the old
    month-end logic in create_privilege_and_sick_leave_1.

    Two ways a month's accrual was lost:
      - OUTER bug: the accrual day fell on month-end (doj.day >= last day
        of month) but the old month-end query did not select the employee
        (doj.day != last day of the DOJ month). Lost both PL and SL.
      - INNER bug: the employee WAS selected on month-end (doj.day == last
        day of the DOJ month) but doj.day > last day of current month, so
        the inner `current_date.day == doj.day` check failed. Lost SL
        always, and PL only for new joiners (doj >= 2026-04-01, whose PL
        condition had the same day check).

    Only due dates on/after the leave allocation's creation date are
    backfilled (earlier ones are assumed settled by the manual credits
    given when the allocation was created). A due date is also skipped
    if a positive allocation ledger entry already exists on that date.
    """
    dry_run = int(dry_run)
    today = date.today()
    period_start = date(2026, 4, 1)
    to_date = date(2026, 12, 31)

    filters = "AND status = 'Active'"
    params = {}
    if employee_id:
        filters = "AND name = %(emp)s AND status = 'Active'"
        params = {"emp": employee_id}

    employees = frappe.db.sql(f"""
        SELECT name, employee_name, date_of_joining, custom_max_pl_allowed
        FROM `tabEmployee`
        WHERE 1=1 {filters}
    """, params, as_dict=True)

    report = []
    applied = []

    for e in employees:
        doj = e.date_of_joining
        doj_month_last_day = calendar.monthrange(doj.year, doj.month)[1]
        doj_plus_one = add_months(doj, 1)
        doj_plus_six = add_months(doj, 6)

        months = []
        cur = period_start
        while cur <= today:
            months.append((cur.year, cur.month))
            cur = add_months(cur, 1)

        for (y, m) in months:
            last_day_of_month = calendar.monthrange(y, m)[1]
            due_date = date(y, m, min(doj.day, last_day_of_month))
            if due_date > today:
                continue

            missed_outer = (doj.day >= last_day_of_month
                            and doj.day != doj_month_last_day)
            missed_inner = (doj.day > last_day_of_month
                            and doj.day == doj_month_last_day)

            def already_credited(leave_type):
                return frappe.db.sql("""
                    SELECT name FROM `tabLeave Ledger Entry`
                    WHERE employee = %(emp)s
                      AND transaction_type = 'Leave Allocation'
                      AND leave_type = %(lt)s
                      AND leaves > 0
                      AND DATE(creation) = %(d)s
                    LIMIT 1
                """, {"emp": e.name, "lt": leave_type, "d": due_date})

            # ---------- PL ----------
            pl_missed = missed_outer or (missed_inner and doj >= period_start)
            pl_eligible = (doj < period_start) or (due_date >= doj_plus_six)
            if pl_missed and pl_eligible:
                pl_alloc = frappe.get_all(
                    "Leave Allocation",
                    filters={"employee": e.name, "leave_type": "Privilege Leave",
                             "to_date": ("<=", to_date), "docstatus": 1},
                    order_by="to_date desc", limit_page_length=1)
                if pl_alloc:
                    la = frappe.get_doc("Leave Allocation", pl_alloc[0].name)
                    if due_date >= getdate(la.creation) and not already_credited("Privilege Leave"):
                        if e.custom_max_pl_allowed == 1:
                            amt = 1.5
                        else:
                            amt = min(1.5, max(0, 18 - la.new_leaves_allocated))
                        report.append({
                            "employee": e.name, "leave_type": "Privilege Leave",
                            "missed_date": str(due_date), "amount": amt,
                            "allocation": la.name,
                            "current_allocated": la.new_leaves_allocated})
                        if not dry_run and amt > 0:
                            la.new_leaves_allocated += amt
                            la.total_leaves_allocated += amt
                            la.save(ignore_permissions=True)
                            applied.append((e.name, "Privilege Leave", str(due_date), amt))
                else:
                    report.append({"employee": e.name, "leave_type": "Privilege Leave",
                                   "missed_date": str(due_date),
                                   "note": "NO ALLOCATION - needs manual creation"})

            # ---------- SL ----------
            sl_missed = missed_outer or missed_inner
            if sl_missed and due_date >= doj_plus_one:
                sl_alloc = frappe.get_all(
                    "Leave Allocation",
                    filters={"employee": e.name, "leave_type": "Sick Leave",
                             "to_date": ("<=", to_date), "docstatus": 1},
                    order_by="to_date desc", limit_page_length=1)
                if sl_alloc:
                    la = frappe.get_doc("Leave Allocation", sl_alloc[0].name)
                    if due_date >= getdate(la.creation) and not already_credited("Sick Leave"):
                        amt = min(1, max(0, 7 - la.new_leaves_allocated))
                        report.append({
                            "employee": e.name, "leave_type": "Sick Leave",
                            "missed_date": str(due_date), "amount": amt,
                            "allocation": la.name,
                            "current_allocated": la.new_leaves_allocated})
                        if not dry_run and amt > 0:
                            la.new_leaves_allocated += amt
                            la.total_leaves_allocated += amt
                            la.save(ignore_permissions=True)
                            applied.append((e.name, "Sick Leave", str(due_date), amt))
                else:
                    report.append({"employee": e.name, "leave_type": "Sick Leave",
                                   "missed_date": str(due_date),
                                   "note": "NO ALLOCATION - needs manual creation"})

    for row in report:
        print(row)
    print(f"\n{'DRY RUN - ' if dry_run else ''}Total missed accrual entries: {len(report)}")
    if not dry_run:
        frappe.db.commit()
        print(f"Applied {len(applied)} corrections")
    return report


@frappe.whitelist()
def create_privilege_leave():
    # Fetch all active employees
    employees = frappe.get_all("Employee", {"status": "Active"}, ["*"])
    current_date = datetime.now().date()
    last_day_of_month = datetime(current_date.year, current_date.month, calendar.monthrange(current_date.year, current_date.month)[1]).date()

    for emp in employees:
        doj = emp.date_of_joining

        existing_allocations = frappe.get_all(
            "Leave Allocation",
            filters={
                "employee": emp.name,
                "leave_type": "Privilege Leave",
                "to_date": "31-12-2024",
                "docstatus": 1,  # Submitted documents
            },
            fields=["name", "new_leaves_allocated"]
        )

        if existing_allocations:
            for allocation in existing_allocations:
                try:
                    allocation_doc = frappe.get_doc("Leave Allocation", allocation["name"])
                    allocation_doc.new_leaves_allocated += 1.5
                    allocation_doc.save(ignore_permissions=True)
                    allocation_doc.submit()
                except OverlapError as e:
                    # Log the error and continue to the next iteration
                    frappe.log_error(f"OverlapError: {e}", "create_privilege_leave")
                    continue
                except Exception as e:
                    # Re-raise the exception if it's not an OverlapError
                    raise
        else:
            # Create a new "Privilege Leave" allocation if not exists
            la = frappe.new_doc("Leave Allocation")
            la.employee = emp.name
            la.leave_type = "Privilege Leave"
            la.new_leaves_allocated = 1.5
            la.from_date = doj
            la.to_date = last_day_of_month

            try:
                la.save(ignore_permissions=True)
                la.submit()
                print('New Leave Allocation created successfully')
            except OverlapError as e:
                # Log the error and continue to the next iteration
                frappe.log_error(f"OverlapError: {e}", "create_privilege_leave")
                continue
            except Exception as e:
                # Re-raise the exception if it's not an OverlapError
                raise


@frappe.whitelist()
def create_privilege_and_sick_leave_testing():
    from frappe.utils import add_months

    # current_date = date.today()
    current_date = date(2026, 7, 25)
    day = current_date.day
    month = current_date.month
    last_day = calendar.monthrange(current_date.year, month)[1]

    if day == last_day:
        # On month-end, process everyone whose accrual day is today or does not
        # exist this month (e.g. DOJ day 30 on Sep-30, DOJ day 29/30/31 in Feb)
        emp = frappe.db.sql("""
            SELECT name, employee_name, date_of_joining, custom_max_pl_allowed
            FROM `tabEmployee`
            WHERE
                DAY(date_of_joining) >= %(day)s
                AND status = 'Active'
        """, {'day': day})
    else:
        emp = frappe.db.sql("""
            SELECT name, employee_name, date_of_joining, custom_max_pl_allowed
            FROM `tabEmployee` 
            WHERE 
                DAY(date_of_joining) = %(day)s 
                AND status = 'Active'
        """, {'day': day})

    # if day == last_day:
    #     emp = frappe.db.sql("""
    #         SELECT name, employee_name, date_of_joining, custom_max_pl_allowed
    #         FROM `tabEmployee` 
    #         WHERE 
    #             name = 'KSL2234'
    #             AND status = 'Active'
    #     """)
    # else:
    #     emp = frappe.db.sql("""
    #         SELECT name, employee_name, date_of_joining, custom_max_pl_allowed
    #         FROM `tabEmployee` 
    #         WHERE 
    #             name = 'KSL2234'
    #             AND status = 'Active'
    #     """)
    
    current_date = date(2026, 7, 25)

    day = current_date.day
    month = current_date.month
    last_day = calendar.monthrange(current_date.year, month)[1]

    print("====================================")
    print("CURRENT DATE:", current_date)
    print("DAY:", day)
    print("LAST DAY:", last_day)
    print("TOTAL EMPLOYEES FOUND:", len(emp))
    print("====================================")

    for e in emp:
        print("====================================")
        print("PROCESSING EMPLOYEE")
        print("====================================")

        employee = e[0]
        doj = e[2]
        custom_max_pl_allowed = e[3]

        print("Employee:", employee)
        print("DOJ:", doj)
        print("Custom Max PL:", custom_max_pl_allowed)

        doj_plus_one = add_months(doj, 1)
        doj_plus_six = add_months(doj, 6)

        print("DOJ + 1 MONTH:", doj_plus_one)
        print("DOJ + 6 MONTHS:", doj_plus_six)

        to_date = date(current_date.year, 12, 31)

        print("TO DATE:", to_date)

        print("Employee:", employee)
        print("DOJ + 6 MONTHS:", doj_plus_six)

        policy_date = date(2026, 4, 1)

        print("POLICY DATE:", policy_date)
        print("DOJ < POLICY DATE:", doj < policy_date)
        print("DOJ >= POLICY DATE:", doj >= policy_date)
        print("CURRENT DATE >= DOJ + 6:", current_date >= doj_plus_six)
        print("CURRENT DAY == DOJ DAY:", current_date.day == doj.day)

        # ================= PL =================
        pl_condition = (
            (doj < policy_date)
            or
            (doj >= policy_date and current_date >= doj_plus_six and current_date.day == doj.day)
        )

        print("====================================")
        print("PL CONDITION:", pl_condition)
        print("====================================")

        if pl_condition:
            print("******** PL BLOCK ENTERED ********")

            # Old employees -> allocation starts from 01-Apr-2026
            if doj < policy_date:
                from_date = date(2026, 4, 1)
            else:
                # New employees -> allocation starts after completing 6 months
                from_date = doj_plus_six

            print("PL FROM DATE:", from_date)
            print("PL TO DATE:", to_date)

            print("PL:")
            print(from_date)
            print(to_date)

            print("Checking existing PL Leave Allocation...")

            pl_exists = frappe.db.exists("Leave Allocation", {
                "employee": employee,
                "leave_type": "Privilege Leave",
                "to_date": ('<=', to_date),
                "docstatus": 1
            })

            print("PL ALLOCATION EXISTS:", pl_exists)

            if pl_exists:
                latest_document = frappe.get_all(
                    "Leave Allocation",
                    filters={
                        "employee": employee,
                        "leave_type": "Privilege Leave",
                        "to_date": ("<=", to_date),
                        "docstatus": 1,
                    },
                    order_by="to_date desc",
                    limit_page_length=1
                )

                print("LATEST PL DOCUMENT:", latest_document)

                la = frappe.get_doc("Leave Allocation", latest_document[0].name)

                print("PL DOCUMENT NAME:", la.name)
                print("CURRENT NEW LEAVES:", la.new_leaves_allocated)
                print("CURRENT TOTAL LEAVES:", la.total_leaves_allocated)

                if custom_max_pl_allowed == 1:
                    allocated_leave_balance = 1.5
                else:
                    if la.new_leaves_allocated < 18:
                        allocated_leave_balance = min(1.5, 18 - la.new_leaves_allocated)
                    else:
                        allocated_leave_balance = 0

                print("ALLOCATED LEAVE BALANCE TO ADD:", allocated_leave_balance)

                # if allocated_leave_balance > 0:
                #     print("ADDING PL:", allocated_leave_balance)

                #     la.new_leaves_allocated += allocated_leave_balance
                #     la.total_leaves_allocated += allocated_leave_balance

                #     print("NEW LEAVES BEFORE SAVE:", la.new_leaves_allocated)
                #     print("TOTAL LEAVES BEFORE SAVE:", la.total_leaves_allocated)

                #     la.save(ignore_permissions=True)

                #     print("PL SAVED SUCCESSFULLY")
                # else:
                #     print("NO PL ADDED - ALLOCATED LEAVE BALANCE IS 0")

                if allocated_leave_balance > 0:
                    print("====================================")
                    print("ABOUT TO UPDATE PL")
                    print("EMPLOYEE:", employee)
                    print("ALLOCATION:", la.name)
                    print("OLD NEW LEAVES:", la.new_leaves_allocated)
                    print("OLD TOTAL LEAVES:", la.total_leaves_allocated)
                    print("ADDING:", allocated_leave_balance)

                    if employee == "KSL1750":
                        print("HI LA")
                        print(la)
                        la.new_leaves_allocated += allocated_leave_balance
                        la.total_leaves_allocated += allocated_leave_balance

                        print("NEW NEW LEAVES:", la.new_leaves_allocated)
                        print("NEW TOTAL LEAVES:", la.total_leaves_allocated)

                        # la.save(ignore_permissions=True)

                        # print("====================================")
                        # print("PL SAVED SUCCESSFULLY")
                        # print("EMPLOYEE:", employee)
                        # print("ALLOCATION:", la.name)
                        # print("====================================")

                    else:
                        print("SKIPPED SAVE - TEST EMPLOYEE ONLY")
                        print("EMPLOYEE:", employee)
                        print("====================================")

            else:
                print("NO EXISTING PL ALLOCATION FOUND")
                print("CREATING NEW PL ALLOCATION")

                # la = frappe.new_doc("Leave Allocation")
                # la.employee = employee
                # la.leave_type = "Privilege Leave"
                # la.new_leaves_allocated = 1.5
                # la.from_date = from_date   
                # la.to_date = to_date
                # la.carry_forward = 1

                # la.save(ignore_permissions=True)

                # print("NEW PL ALLOCATION SAVED:", la.name)

                # la.submit()

                # print("NEW PL ALLOCATION SUBMITTED:", la.name)

        # ================= SL (1 MONTH) =================
        # if current_date == doj_plus_one:
        if current_date >= doj_plus_one and current_date.day == doj.day:

            from_date = doj_plus_one 

            print("******** SL BLOCK ENTERED ********")
            print("SL FROM DATE:", from_date)
            print("SL TO DATE:", to_date)

            if frappe.db.exists("Leave Allocation", {
                "employee": employee,
                "leave_type": "Sick Leave",
                "to_date": ('<=', to_date),
                "docstatus": 1
            }):
                latest_document = frappe.get_all(
                    "Leave Allocation",
                    filters={
                        "employee": employee,
                        "leave_type": "Sick Leave",
                        "to_date": ("<=", to_date),
                        "docstatus": 1,
                    },
                    order_by="to_date desc",
                    limit_page_length=1
                )

                la = frappe.get_doc("Leave Allocation", latest_document[0].name)

                print("SL DOCUMENT NAME:", la.name)
                print("CURRENT SL LEAVES:", la.new_leaves_allocated)

                if la.new_leaves_allocated < 7:
                    allocated_leave_balance = min(1, 7 - la.new_leaves_allocated)

                    print("SL ALLOCATED LEAVE BALANCE TO ADD:", allocated_leave_balance)

                    la.new_leaves_allocated += allocated_leave_balance
                    la.total_leaves_allocated += allocated_leave_balance

                    print("NEW SL LEAVES BEFORE SAVE:", la.new_leaves_allocated)
                    print("TOTAL SL LEAVES BEFORE SAVE:", la.total_leaves_allocated)

            #         la.save(ignore_permissions=True)

            #         print("SL SAVED SUCCESSFULLY")
            #     else:
            #         print("NO SL ADDED - ALREADY REACHED 7")

            else:
                print("NO EXISTING SL ALLOCATION FOUND")
                print("CREATING NEW SL ALLOCATION")

            #     la = frappe.new_doc("Leave Allocation")
            #     la.employee = employee
            #     la.leave_type = "Sick Leave"
            #     la.new_leaves_allocated = 1
            #     la.from_date = from_date 
            #     la.to_date = to_date

            #     la.save(ignore_permissions=True)

            #     print("NEW SL ALLOCATION SAVED:", la.name)

            #     la.submit()

            #     print("NEW SL ALLOCATION SUBMITTED:", la.name)