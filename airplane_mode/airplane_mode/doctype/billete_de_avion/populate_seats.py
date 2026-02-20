import frappe
import random

def execute():
    # Buscamos todos los billetes que tengan el campo 'seat' vacío
    tickets = frappe.get_all("Billete de Avion", filters={'seat': ('is', 'not set')}, fields=['name'])
    
    for t in tickets:
        # Generamos un asiento aleatorio (ejemplo: 15A, 22C...)
        random_seat = f"{random.randint(1, 99)}{random.choice(['A', 'B', 'C', 'D', 'E', 'F'])}"
        
        # Actualizamos el documento directamente en la base de datos
        frappe.db.set_value("Billete de Avion", t.name, "seat", random_seat, update_modified=False)
    
    # Confirmamos los cambios
    frappe.db.commit()
