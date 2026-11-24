frappe.ui.form.on("Job Applicant", {
	refresh(frm) {
		// allow Job Offer creation before CEO approval of the applicant,
		// any time the applicant is not Rejected/Cancelled.
		if (
			!frm.doc.__islocal &&
			frm.doc.status !== "Accepted" &&
			!["Rejected", "Cancelled"].includes(frm.doc.workflow_state)
		) {
			if (frm.doc.__onload && frm.doc.__onload.job_offer) {
				frm.add_custom_button(
					__("Job Offer"),
					function () {
						frappe.set_route("Form", "Job Offer", frm.doc.__onload.job_offer);
					},
					__("View")
				);
			} else {
				frm.add_custom_button(
					__("Job Offer"),
					function () {
						frappe.route_options = {
							job_applicant: frm.doc.name,
							applicant_name: frm.doc.applicant_name,
							applicant_email: frm.doc.email_id,
							designation: frm.doc.job_opening || frm.doc.designation,
						};
						frappe.new_doc("Job Offer");
					},
					__("Create")
				);
			}
		}
	},
});
