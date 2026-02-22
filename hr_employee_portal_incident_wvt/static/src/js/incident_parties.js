/** @odoo-module **/

import publicWidget from "@web/legacy/js/public/public_widget";

publicWidget.registry.AddParty = publicWidget.Widget.extend({
    selector: "#add_party",
    events: {
        click: "_onClickAddParty",
    },

    _onClickAddParty: function (ev) {
        ev.preventDefault();
        const partiesTable = document.querySelector("#parties_table");
        if (!partiesTable) return;

        const index = partiesTable.querySelectorAll("tr").length;

        const row = `
            <tr>
                <td><input type="text" name="party_name_${index}" class="form-control"/></td>
                <td><input type="text" name="party_mobile_${index}" class="form-control"/></td>
                <td><input type="text" name="party_address_${index}" class="form-control"/></td>
                <td><button type="button" class="btn btn-danger btn-sm remove-party">X</button></td>
            </tr>`;
        partiesTable.insertAdjacentHTML("beforeend", row);

        partiesTable.addEventListener("click", (e) => {
            if (e.target.classList.contains("remove-party")) {
                e.target.closest("tr").remove();
            }
        });
    },
});
