(function () {
    const scripts = [
        "/devnix_hr_employee_portal/static/src/assets/js/icons/feather-icon/feather.min.js",
        "/devnix_hr_employee_portal/static/src/assets/js/icons/feather-icon/feather-icon.js",
        "/devnix_hr_employee_portal/static/src/assets/js/scrollbar/simplebar.js",
        "/devnix_hr_employee_portal/static/src/assets/js/scrollbar/custom.js",
        "/devnix_hr_employee_portal/static/src/assets/js/config.js",
        "/devnix_hr_employee_portal/static/src/assets/js/sidebar-menu.js",
        "/devnix_hr_employee_portal/static/src/assets/js/sidebar-pin.js",
        "/devnix_hr_employee_portal/static/src/assets/js/slick/slick.min.js",
        "/devnix_hr_employee_portal/static/src/assets/js/header-slick.js",
        "/devnix_hr_employee_portal/static/src/assets/js/prism/prism.min.js",
        "/devnix_hr_employee_portal/static/src/assets/js/clipboard/clipboard.min.js",
        "/devnix_hr_employee_portal/static/src/assets/js/custom-card/custom-card.js",
        "/devnix_hr_employee_portal/static/src/assets/js/typeahead/handlebars.js",
        "/devnix_hr_employee_portal/static/src/assets/js/typeahead/typeahead.bundle.js",
        "/devnix_hr_employee_portal/static/src/assets/js/typeahead/typeahead.custom.js",
        "/devnix_hr_employee_portal/static/src/assets/js/typeahead-search/handlebars.js",
        "/devnix_hr_employee_portal/static/src/assets/js/typeahead-search/typeahead-custom.js",
        "/devnix_hr_employee_portal/static/src/assets/js/script.js",
        // "/devnix_hr_employee_portal/static/src/assets/js/theme-customizer/customizer.js",
        "/devnix_hr_employee_portal/static/src/assets/js/datatable/datatables/jquery.dataTables.min.js",
        "/devnix_hr_employee_portal/static/src/assets/js/datatable/datatable-extension/dataTables.buttons.min.js",
        "/devnix_hr_employee_portal/static/src/assets/js/datatable/datatable-extension/jszip.min.js",
        "/devnix_hr_employee_portal/static/src/assets/js/datatable/datatable-extension/buttons.colVis.min.js",
        "/devnix_hr_employee_portal/static/src/assets/js/datatable/datatable-extension/pdfmake.min.js",
        "/devnix_hr_employee_portal/static/src/assets/js/datatable/datatable-extension/vfs_fonts.js",
        "/devnix_hr_employee_portal/static/src/assets/js/datatable/datatable-extension/dataTables.autoFill.min.js",
        "/devnix_hr_employee_portal/static/src/assets/js/datatable/datatable-extension/dataTables.select.min.js",
        "/devnix_hr_employee_portal/static/src/assets/js/datatable/datatable-extension/buttons.bootstrap4.min.js",
        "/devnix_hr_employee_portal/static/src/assets/js/datatable/datatable-extension/buttons.html5.min.js",
        "/devnix_hr_employee_portal/static/src/assets/js/datatable/datatable-extension/buttons.print.min.js",
        "/devnix_hr_employee_portal/static/src/assets/js/datatable/datatable-extension/dataTables.bootstrap4.min.js",
        "/devnix_hr_employee_portal/static/src/assets/js/datatable/datatable-extension/dataTables.responsive.min.js",
        "/devnix_hr_employee_portal/static/src/assets/js/datatable/datatable-extension/responsive.bootstrap4.min.js",
        "/devnix_hr_employee_portal/static/src/assets/js/datatable/datatable-extension/dataTables.keyTable.min.js",
        "/devnix_hr_employee_portal/static/src/assets/js/datatable/datatable-extension/dataTables.colReorder.min.js",
        "/devnix_hr_employee_portal/static/src/assets/js/datatable/datatable-extension/dataTables.fixedHeader.min.js",
        "/devnix_hr_employee_portal/static/src/assets/js/datatable/datatable-extension/dataTables.rowReorder.min.js",
        "/devnix_hr_employee_portal/static/src/assets/js/datatable/datatable-extension/dataTables.scroller.min.js",
        "/devnix_hr_employee_portal/static/src/assets/js/datatable/datatable-extension/custom.js",
        "/devnix_hr_employee_portal/static/src/js/custom.js",
    ];

    scripts.forEach((script) => {
        const scriptTag = document.createElement('script');
        scriptTag.src = script;
        scriptTag.async = false; // Ensures the order of scripts
        document.head.appendChild(scriptTag);
    });
})();