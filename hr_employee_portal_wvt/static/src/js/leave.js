odoo.define("hr_employee_portal_wvt.leave", [], function () {
    console.log("✅ hr_employee_portal_wvt.leave loaded");

    $(document).on("change", 'select[name="holiday_status_id"]', function () {
        const selected = $(this).find("option:selected");
        const maxLeaves = selected.data("max_leaves");

        if (maxLeaves === undefined || maxLeaves === null || maxLeaves === 0) {
            let html = `<h3>Leave Balance</h3>`;
            html += `<p class="mb-0">Unlimited Leaves</p>`;
            $("#leave_details").html(html);
        }
    });
});
