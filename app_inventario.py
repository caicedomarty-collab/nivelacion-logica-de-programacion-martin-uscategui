import tkinter as tk
from tkinter import ttk, messagebox

class InventarioApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestión de Inventario")
        self.root.geometry("600x450")
        
        # Base de datos en memoria (Diccionario)
        self.inventario = {}
        
        self.crear_interfaz()

    def crear_interfaz(self):
        # --- Formulario de Entrada ---
        frame_form = tk.Frame(self.root)
        frame_form.pack(pady=10)

        tk.Label(frame_form, text="Producto:").grid(row=0, column=0, padx=5, pady=5)
        self.entry_nombre = tk.Entry(frame_form)
        self.entry_nombre.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(frame_form, text="Cantidad:").grid(row=1, column=0, padx=5, pady=5)
        self.entry_cantidad = tk.Entry(frame_form)
        self.entry_cantidad.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(frame_form, text="Precio Unitario:").grid(row=2, column=0, padx=5, pady=5)
        self.entry_precio = tk.Entry(frame_form)
        self.entry_precio.grid(row=2, column=1, padx=5, pady=5)

        # --- Botones de Acción (CRUD) ---
        frame_botones = tk.Frame(self.root)
        frame_botones.pack(pady=10)

        tk.Button(frame_botones, text="Registrar", command=self.registrar).grid(row=0, column=0, padx=5)
        tk.Button(frame_botones, text="Modificar", command=self.modificar).grid(row=0, column=1, padx=5)
        tk.Button(frame_botones, text="Eliminar", command=self.eliminar).grid(row=0, column=2, padx=5)

        # --- Tabla para mostrar datos ---
        self.tree = ttk.Treeview(self.root, columns=("Cantidad", "Precio", "Estado"), show="headings")
        self.tree.heading("Cantidad", text="Cantidad")
        self.tree.heading("Precio", text="Precio Unitario")
        self.tree.heading("Estado", text="Estado/Alerta")
        self.tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    # --- Lógica de Negocio ---
    def validar_campos(self, nombre, cantidad, precio):
        if not nombre or not cantidad or not precio:
            messagebox.showwarning("Error de Validación", "Todos los campos son obligatorios.")
            return False
        try:
            int(cantidad)
            float(precio)
            return True
        except ValueError:
            messagebox.showwarning("Error de Formato", "Cantidad debe ser un número entero y Precio un número decimal.")
            return False

    def calcular_estado(self, cantidad):
        # Lógica: Alerta por stock bajo
        return "⚠️ Stock Bajo" if cantidad < 5 else "✅ Disponible"

    def actualizar_tabla(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        for nombre, datos in self.inventario.items():
            estado = self.calcular_estado(datos['cantidad'])
            self.tree.insert("", tk.END, iid=nombre, text=nombre, values=(datos['cantidad'], f"${datos['precio']}", estado))

    def registrar(self):
        nombre = self.entry_nombre.get().strip()
        cantidad = self.entry_cantidad.get().strip()
        precio = self.entry_precio.get().strip()

        if self.validar_campos(nombre, cantidad, precio):
            if nombre in self.inventario:
                messagebox.showerror("Error", "El producto ya existe.")
            else:
                self.inventario[nombre] = {'cantidad': int(cantidad), 'precio': float(precio)}
                self.actualizar_tabla()
                self.limpiar_campos()
                messagebox.showinfo("Éxito", f"Producto {nombre} registrado.")

    def modificar(self):
        nombre = self.entry_nombre.get().strip()
        cantidad = self.entry_cantidad.get().strip()
        precio = self.entry_precio.get().strip()

        if nombre not in self.inventario:
            messagebox.showerror("Error", "El producto no existe en el inventario.")
            return

        if self.validar_campos(nombre, cantidad, precio):
            self.inventario[nombre] = {'cantidad': int(cantidad), 'precio': float(precio)}
            self.actualizar_tabla()
            self.limpiar_campos()
            messagebox.showinfo("Éxito", "Producto modificado correctamente.")

    def eliminar(self):
        nombre = self.entry_nombre.get().strip()
        if not nombre:
            messagebox.showwarning("Error", "Debe ingresar el nombre del producto a eliminar.")
            return
            
        if nombre in self.inventario:
            del self.inventario[nombre]
            self.actualizar_tabla()
            self.limpiar_campos()
            messagebox.showinfo("Éxito", "Producto eliminado.")
        else:
            messagebox.showerror("Error", "Producto no encontrado.")

    def limpiar_campos(self):
        self.entry_nombre.delete(0, tk.END)
        self.entry_cantidad.delete(0, tk.END)
        self.entry_precio.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = InventarioApp(root)
    root.mainloop()