import frappe
import random
from frappe.model.document import Document

class Billetedeavion(Document):
    def validate(self):
        # Autocompletar desde Vuelo
        if self.vuelo:
            try:
                vuelo_doc = frappe.get_doc("Vuelo", self.vuelo)
                self.avion = vuelo_doc.avion
                self.codigo_fuente_del_aeropuerto = vuelo_doc.codigo_aeropuerto_de_salida
                self.fecha_de_salida = vuelo_doc.fecha_salida
                self.duracion_de_vuelo = vuelo_doc.duracion

                if not self.precio_total:
                    self.precio_total = vuelo_doc.precio_estandar
            except Exception:
                pass

    def before_insert(self):
        # Asignar asiento aleatorio
        if not getattr(self, "asiento", None):
            numero = random.randint(1, 99)
            letra = random.choice(['A', 'B', 'C', 'D', 'E', 'F'])
            self.asiento = f"{numero}{letra}"

    def before_submit(self):
        # Usamos .get() para evitar errores si el campo no existe en el objeto
        if self.get("status") != "Boarded":
            frappe.throw("No se puede enviar el billete: El estado debe ser 'Boarded'.")
