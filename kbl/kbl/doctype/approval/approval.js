// Copyright (c) 2025, TEAMPRO and contributors
// For license information, please see license.txt

frappe.ui.form.on('Approval', {
	refresh: function(frm) {
		frm.disable_save()
		$('*[data-fieldname="la_approval"]').find('.grid-remove-rows').hide();
		$('*[data-fieldname="la_approval"]').find('.grid-remove-all-rows').hide();
		$('*[data-fieldname="la_approval"]').find('.grid-add-row').remove()

		$('*[data-fieldname="att_approval"]').find('.grid-remove-rows').hide();
		$('*[data-fieldname="att_approval"]').find('.grid-remove-all-rows').hide();
		$('*[data-fieldname="att_approval"]').find('.grid-add-row').remove()
		// Leave Approval
		frm.fields_dict["la_approval"].grid.add_custom_button(__('Reject'),
			function () {
				$.each(frm.doc.la_approval, function (i, d) {
					if (d.__checked == 1) {
						frm.call('submit_leave_doc', {
							doctype: "Leave Application",
							name: d.leave_application,
							workflow_state: 'Rejected'
						}).then(r => {
							frm.get_field("la_approval").grid.grid_rows[d.idx - 1].remove();
						})
					}
					frm.refresh_field('la_approval')
				})
			}).addClass('btn-danger')

		frm.fields_dict["la_approval"].grid.add_custom_button(__('Approve'),
			function () {
				$.each(frm.doc.la_approval, function (i, d) {
					if (d.__checked == 1) {
						if (d.workflow_state == 'Pending For Leave Approver') {
							frappe.msgprint(__("The Leave Application {0} has been Move Approved", [d.leave_application]));
							frm.call('submit_leave_doc', {
								doctype: "Leave Application",
								name: d.leave_application,
								workflow_state: 'Approved'
							}).then(r => {
								frm.get_field("la_approval").grid.grid_rows[d.idx - 1].remove();
								
							})
							frm.refresh_field('la_approval')
						}
						// if (d.workflow_state == 'SM Pending') {
						// 	frappe.msgprint(__("The Leave Application {0} has been Move to HR Pending", [d.leave_application]));
						// 	frm.call('submit_leave_doc', {
						// 		doctype: "Leave Application",
						// 		name: d.leave_application,
						// 		workflow_state: 'HR Pending'
						// 	}).then(r => {
						// 		frm.get_field("la_approval").grid.grid_rows[d.idx - 1].remove();
								
						// 	})
						// 	frm.refresh_field('la_approval')
						// }
						// if (d.workflow_state == 'HR Pending') {
						// 	frappe.msgprint(__("The Leave Application {0} has been Approved", [d.leave_application]));
						// 	frm.call('submit_leave_doc', {
						// 		doctype: "Leave Application",
						// 		name: d.leave_application,
						// 		workflow_state: 'Approved'
						// 	}).then(r => {
						// 		frm.refresh_field('la_approval')
						// 		frm.get_field("la_approval").grid.grid_rows[d.idx - 1].remove();
								
						// 	})
							
						// }
					}
				})
			}).addClass('btn-primary').css({ "margin-left": "10px", "margin-right": "10px" })

		// LA Table-FM
		if (frappe.user.has_role(['Leave Approver'])) {
			frappe.db.get_value('Employee',{'user_id':frappe.session.user},['name'])
			.then(r => {
			frappe.call({
				"method": "frappe.client.get_list",
				"args": {
					"doctype": "Leave Application",
					"filters": [
						['workflow_state', '=', 'Pending For Leave Approver'],
						['employee','!=',r.message.name]
					],
					'field':['*'],
					limit_page_length:0
				},
				callback(r) {
					$.each(r.message, function (i, d) {
						frappe.call({
							"method": "frappe.client.get",
							"args": {
								"doctype": "Leave Application",
								"name": d.name
							},
							freeze: true,
							freeze_message: "Loading...",
							callback(r) {
								frm.add_child('la_approval', {
									'leave_application': r.message.name,
									'employee': r.message.employee,
									'employee_name': r.message.employee_name,
									'workflow_state': r.message.workflow_state,
									'request_date': r.message.request_date,
									'department': r.message.department,
									'leave_type': r.message.leave_type,
									'leave_balance': r.message.leave_balance,
									'from_date': r.message.from_date,
									'half_day': r.message.half_day,
									'half_day_date': r.message.half_day_date,
									'total_leave_days': r.message.total_leave_days,
									'session': r.message.custom_session,
									'description': r.message.to_time,
									'leave_approver': r.message.leave_approver,
									'leave_approver_name': r.message.leave_approver_name,
									'to_date': r.message.to_date,
									'approver_name':r.message.custom_first_manager_name,
									'first_manager':r.message.custom_first_manager_name,
									'second_manager':r.message.custom_second_manager_name,
								})
								frm.refresh_field('la_approval')
							}
						})

					})
				}
			})
		})
		}


	// //Attendance Approval
	// 	if (frappe.user.has_role(['Attendance Approver'])) {
	// 		frappe.db.get_value('Employee',{'user_id':frappe.session.user},['name'])
	// 		.then(r => {
	// 		frappe.call({
	// 			"method": "frappe.client.get_list",
	// 			"args": {
	// 				"doctype": "Attendance",
	// 				"filters": [
	// 					['workflow_state', '=', 'Pending for Sales Manager'],
	// 					['employee','!=',r.message.name]
	// 				],
	// 				'field':['*'],
	// 				limit_page_length: 500
	// 			},
	// 			callback(r) {
	// 				$.each(r.message, function (i, d) {
	// 					frappe.call({
	// 						"method": "frappe.client.get",
	// 						"args": {
	// 							"doctype": "Attendance",
	// 							"name": d.name
	// 						},
	// 						freeze: true,
	// 						freeze_message: "Loading...",
	// 						callback(r) {
	// 							frm.add_child('att_approval', {
	// 								'attendance': r.message.name,
	// 								'employee': r.message.employee,
	// 								'employee_name': r.message.employee_name,
	// 								'workflow_state': r.message.workflow_state,
	// 								'attendance_date': r.message.attendance_date,
	// 								'designation': r.message.designation,
	// 								'department': r.message.department,
	// 							})
	// 							frm.refresh_field('att_approval')
	// 						}
	// 					})

	// 				})
	// 			}
	// 		})
	// 	})
	// 	}
	// 	// ATT Reject
	// 		frm.fields_dict["att_approval"].grid.add_custom_button(__('Reject'),
	// 			function () {
	// 				$.each(frm.doc.att_approval, function (i, d) {
	// 					if (d.__checked == 1) {
	// 						frm.call('submit_att_doc', {
	// 							doctype: "Attendance",
	// 							name: d.attendance,
	// 							workflow_state: 'Rejected'
	// 						}).then(r => {
	// 							frm.get_field("att_approval").grid.grid_rows[d.idx - 1].remove();
	// 						})
	// 					}
	// 					frm.refresh_field('att_approval')
	// 				})
	// 			}).addClass('btn-danger')
        
			
	// 		frm.fields_dict["att_approval"].grid.add_custom_button(__('Approve'),
	// 			function () {
	// 				$.each(frm.doc.att_approval, function (i, d) {
	// 					if (d.__checked == 1) {
	// 						if (d.workflow_state == 'Pending for Sales Manager') {
	// 							frappe.msgprint(__("The Attendance {0} has been Approved", [d.attendance]));
	// 							frm.call('submit_leave_doc', {
	// 								doctype: "Attendance",
	// 								name: d.attendance,
	// 								workflow_state: 'Approved'
	// 							}).then(r => {
	// 								frm.get_field("att_approval").grid.grid_rows[d.idx - 1].remove();
									
	// 							})
	// 							frm.refresh_field('att_approval')
	// 						}
	// 						// if (d.workflow_state == 'SM Pending') {
	// 						// 	frappe.msgprint(__("The Leave Application {0} has been Move to HR Pending", [d.leave_application]));
	// 						// 	frm.call('submit_leave_doc', {
	// 						// 		doctype: "Leave Application",
	// 						// 		name: d.leave_application,
	// 						// 		workflow_state: 'HR Pending'
	// 						// 	}).then(r => {
	// 						// 		frm.get_field("att_approval").grid.grid_rows[d.idx - 1].remove();
									
	// 						// 	})
	// 						// 	frm.refresh_field('la_approval')
	// 						// }
	// 						// if (d.workflow_state == 'HR Pending') {
	// 						// 	frappe.msgprint(__("The Leave Application {0} has been Approved", [d.leave_application]));
	// 						// 	frm.call('submit_leave_doc', {
	// 						// 		doctype: "Leave Application",
	// 						// 		name: d.leave_application,
	// 						// 		workflow_state: 'Approved'
	// 						// 	}).then(r => {
	// 						// 		frm.refresh_field('la_approval')
	// 						// 		frm.get_field("la_approval").grid.grid_rows[d.idx - 1].remove();
									
	// 						// 	})
								
	// 						// }
	// 					}
	// 				})
	// 			}).addClass('btn-primary').css({ "margin-left": "10px", "margin-right": "10px" })

		// Attendance Approval
			if (frappe.user.has_role(['Attendance Approver'])) {
				frappe.db.get_value('Employee', { 'user_id': frappe.session.user }, 'name')
					.then(r => {
						let emp = r.message.name;

						frappe.call({
							method: "frappe.client.get_list",
							args: {
								doctype: "Attendance",
								filters: [
									['workflow_state', '=', 'Pending for Sales Manager'],
									['employee', '!=', emp],
									['attendance_date', '>=', frappe.datetime.add_days(frappe.datetime.nowdate(), -31)]
								],
								fields: ['name', 'employee', 'employee_name', 'workflow_state',
										'attendance_date', 'designation', 'department'],
								limit_page_length:0
							},
							callback(res) {
								if (res.message && res.message.length) {
									res.message.forEach(d => {
										frm.add_child('att_approval', {
											'attendance': d.name,
											'employee': d.employee,
											'employee_name': d.employee_name,
											'workflow_state': d.workflow_state,
											'attendance_date': d.attendance_date,
											'designation': d.designation,
											'department': d.department
										});
									});
									frm.refresh_field('att_approval');
								}
							}
						});
					});
			}

			// ATT Reject
			frm.fields_dict["att_approval"].grid.add_custom_button(__('Reject'), function () {
				let selected = frm.doc.att_approval.filter(d => d.__checked == 1);

				selected.forEach(d => {
					frm.call('submit_att_doc', {
						doctype: "Attendance",
						name: d.attendance,
						workflow_state: 'Rejected'
					}).then(() => {
						frappe.msgprint(__("The Attendance {0} has been Rejected", [d.attendance]));
						frappe.utils.remove_child(frm, "att_approval", d.idx);
					});
				});

				frm.refresh_field('att_approval');
			}).addClass('btn-danger');


			// ATT Approve
			frm.fields_dict["att_approval"].grid.add_custom_button(__('Approve'), function () {
				let selected = frm.doc.att_approval.filter(d => d.__checked == 1);

				selected.forEach(d => {
					if (d.workflow_state == 'Pending for Sales Manager') {
						frm.call('submit_att_doc', {
							doctype: "Attendance",
							name: d.attendance,
							workflow_state: d.workflow_state
						}).then(() => {
							frappe.msgprint(__("The Attendance {0} has been Approved", [d.attendance]));
							frappe.utils.remove_child(frm, "att_approval", d.idx);
						});
					}
				});

				frm.refresh_field('att_approval');
			}).addClass('btn-primary').css({ "margin-left": "10px", "margin-right": "10px" });



		// // Attendance Approval
		// 	if (frappe.user.has_role(['Attendance Approver', 'Sales Person User', 'HR User', 'HR Manager'])) {
		// 		frappe.db.get_value('Employee', { 'user_id': frappe.session.user }, 'name')
		// 			.then(r => {
		// 				let emp = r.message.name;

		// 				// --- Role based workflow_state filter ---
		// 				let role_based_state = "";
		// 				if (frappe.user.has_role('Attendance Approver')) {
		// 					role_based_state = "Pending for Sales Manager";
		// 				}
		// 				if (frappe.user.has_role('Sales Person User')) {
		// 					role_based_state = "Pending for Reporting Manager";
		// 				}
		// 				if (frappe.user.has_role('HR User')) {
		// 					role_based_state = "Pending for HR";
		// 				}
		// 				if (frappe.user.has_role('HR Manager')) {
		// 					role_based_state = "HR Approved";
		// 				}

		// 				frappe.call({
		// 					method: "frappe.client.get_list",
		// 					args: {
		// 						doctype: "Attendance",
		// 						filters: [
		// 							['workflow_state', '=', role_based_state],
		// 							['employee', '!=', emp],
		// 							['attendance_date', '>=', frappe.datetime.add_days(frappe.datetime.nowdate(), -31)]
		// 						],
		// 						fields: [
		// 							'name', 'employee', 'employee_name', 'workflow_state',
		// 							'attendance_date', 'designation', 'department'
		// 						],
		// 						limit_page_length: 0
		// 					},
		// 					callback(res) {
		// 						if (res.message && res.message.length) {
		// 							res.message.forEach(d => {
		// 								frm.add_child('att_approval', {
		// 									'attendance': d.name,
		// 									'employee': d.employee,
		// 									'employee_name': d.employee_name,
		// 									'workflow_state': d.workflow_state,
		// 									'attendance_date': d.attendance_date,
		// 									'designation': d.designation,
		// 									'department': d.department
		// 								});
		// 							});
		// 							frm.refresh_field('att_approval');
		// 						}
		// 					}
		// 				});
		// 			});
		// 	}

		// 	// ATT Reject
		// 	frm.fields_dict["att_approval"].grid.add_custom_button(__('Reject'), function () {
		// 		let selected = frm.doc.att_approval.filter(d => d.__checked == 1);

		// 		selected.forEach(d => {
		// 			frm.call('submit_att_doc', {
		// 				doctype: "Attendance",
		// 				name: d.attendance,
		// 				workflow_state: 'Rejected'
		// 			}).then(() => {
		// 				frappe.msgprint(__("The Attendance {0} has been Rejected", [d.attendance]));
		// 				frappe.utils.remove_child(frm, "att_approval", d.idx);
		// 			});
		// 		});

		// 		frm.refresh_field('att_approval');
		// 	}).addClass('btn-danger');

		// 	// ATT Approve
		// 	frm.fields_dict["att_approval"].grid.add_custom_button(__('Approve'), function () {
		// 		let selected = frm.doc.att_approval.filter(d => d.__checked == 1);

		// 		selected.forEach(d => {
		// 			frm.call('submit_att_doc', {
		// 				doctype: "Attendance",
		// 				name: d.attendance,
		// 				workflow_state: d.workflow_state
		// 			}).then(() => {
		// 				frappe.msgprint(__("The Attendance {0} has been Approved", [d.attendance]));
		// 				frappe.utils.remove_child(frm, "att_approval", d.idx);
		// 			});
		// 		});

		// 		frm.refresh_field('att_approval');
		// 	}).addClass('btn-primary').css({ "margin-left": "10px", "margin-right": "10px" });

	}
});
