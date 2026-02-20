import frappe
from frappe.model.document import Document

class nombre_cliente(Document):
    def before_save(self):
        # Usamos .get() para evitar errores si el campo está vacío
        nombre = self.get("nombre_cliente") or ""
        apellido = self.get("apellido") or ""
        
        # Guardamos en el campo nuevo que creaste
        self.nombre_completo = f"{nombre} {apellido}".strip()
