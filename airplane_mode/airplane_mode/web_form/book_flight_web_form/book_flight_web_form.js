frappe.ready(function() {
    const params = new URLSearchParams(window.location.search);
    const vuelo_id = params.get('vuelo');

    if (vuelo_id) {
        frappe.web_form.set_value('vuelo', vuelo_id);

        frappe.call({
            method: 'frappe.client.get_value',
            args: {
                doctype: 'Vuelo',
                filters: { name: vuelo_id },
                fieldname: ['avion', 'codigo_aeropuerto_de_salida', 'fecha_salida', 'duracion', 'precio_estandar']
            },
            callback: (r) => {
                if (r.message) {
                    // Forzamos el valor en los campos del billete
                    frappe.web_form.set_value('avion', r.message.avion);
                    frappe.web_form.set_value('codigo_fuente_del_aeropuerto', r.message.codigo_aeropuerto_de_salida);
                    frappe.web_form.set_value('fecha_de_salida', r.message.fecha_salida);
                    frappe.web_form.set_value('duracion_de_vuelo', r.message.duracion);
                    frappe.web_form.set_value('precio_total', r.message.precio_estandar);
                }
            }
        });
    }
});
