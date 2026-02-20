import frappe
from frappe.website.website_generator import WebsiteGenerator

class Vuelo(WebsiteGenerator):
    pass

@frappe.whitelist()
def marcar_todos_a_bordo(vuelo_id):
    # Asegúrate de que el nombre del DocType sea 'Billete de avion'
    # y el campo de relación sea 'vuelo'
    frappe.db.set_value('Billete de avion', {'vuelo': vuelo_id}, 'estado', 'Boarded')
    frappe.db.commit()
