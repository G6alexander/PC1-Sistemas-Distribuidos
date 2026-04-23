import requests
import tkinter as tk
from tkinter import messagebox

# URL donde está escuchando tu middleware Java
BASE_URL = "http://localhost:8080/api"

def crear_producto():
    # Obtener datos de las cajitas de texto
    nombre = entry_nombre.get()
    precio = entry_precio.get()
    stock = entry_stock.get()
    
    if not nombre or not precio or not stock:
        messagebox.showwarning("Advertencia", "Llene todos los campos del producto.")
        return

    payload = {"nombre": nombre, "precio": float(precio), "stock": int(stock)}
    
    try:
        # Enviar petición POST al middleware
        response = requests.post(f"{BASE_URL}/productos", json=payload)
        data = response.json()
        
        # Mostrar resultado en el cuadro de texto inferior
        text_area.delete(1.0, tk.END)
        if response.status_code == 200:
            text_area.insert(tk.END, f"✅ Éxito: {data['mensaje']}")
        else:
            text_area.insert(tk.END, f"❌ Error: {data.get('error')}")
            
    except requests.exceptions.RequestException as e:
        text_area.delete(1.0, tk.END)
        text_area.insert(tk.END, f"❌ Error de conexión al Middleware:\n{e}")

def registrar_pedido():
    # Obtener datos de las cajitas de texto
    id_pedido = entry_id_pedido.get()
    id_producto = entry_id_producto.get()
    cantidad = entry_cantidad.get()
    precio = entry_precio_pedido.get()
    
    if not id_pedido or not id_producto or not cantidad or not precio:
        messagebox.showwarning("Advertencia", "Llene todos los campos del pedido.")
        return

    payload = {
        "idPedido": int(id_pedido),
        "idProducto": int(id_producto),
        "cantidad": int(cantidad),
        "precioUnidad": float(precio)
    }
    
    try:
        # Enviar petición POST al middleware
        response = requests.post(f"{BASE_URL}/pedidos", json=payload)
        data = response.json()
        
        # Mostrar resultado en el cuadro de texto inferior
        text_area.delete(1.0, tk.END)
        if response.status_code == 200:
            text_area.insert(tk.END, f"✅ Éxito: {data['mensaje']}")
        else:
            # Gestiona errores de negocio (Ej. stock insuficiente desde el ACID de Java)
            text_area.insert(tk.END, f"⚠️ Operación denegada: {data.get('error')}")
            
    except requests.exceptions.RequestException as e:
        text_area.delete(1.0, tk.END)
        text_area.insert(tk.END, f"❌ Error de conexión al Middleware:\n{e}")

# ==========================================
#        CONFIGURACIÓN DE LA VENTANA
# ==========================================
ventana = tk.Tk()
ventana.title("Sistema Distribuido Neptuno - Cliente Python")
ventana.geometry("500x650")

# --- Sección: Registrar Producto ---
tk.Label(ventana, text="--- Registrar Nuevo Producto ---", font=('Arial', 10, 'bold')).pack(pady=5)

tk.Label(ventana, text="Nombre del producto:").pack()
entry_nombre = tk.Entry(ventana)
entry_nombre.pack()

tk.Label(ventana, text="Precio unitario:").pack()
entry_precio = tk.Entry(ventana)
entry_precio.pack()

tk.Label(ventana, text="Stock inicial:").pack()
entry_stock = tk.Entry(ventana)
entry_stock.pack()

btn_producto = tk.Button(ventana, text="Registrar Producto", command=crear_producto, bg="green", fg="white")
btn_producto.pack(pady=10)

# Separador visual
tk.Frame(ventana, height=2, bd=1, relief=tk.SUNKEN).pack(fill=tk.X, padx=20, pady=5)

# --- Sección: Generar Pedido ---
tk.Label(ventana, text="--- Generar Pedido ---", font=('Arial', 10, 'bold')).pack(pady=5)

tk.Label(ventana, text="ID del Pedido:").pack()
entry_id_pedido = tk.Entry(ventana)
entry_id_pedido.pack()

tk.Label(ventana, text="ID del Producto:").pack()
entry_id_producto = tk.Entry(ventana)
entry_id_producto.pack()

tk.Label(ventana, text="Cantidad deseada:").pack()
entry_cantidad = tk.Entry(ventana)
entry_cantidad.pack()

tk.Label(ventana, text="Precio Unidad:").pack()
entry_precio_pedido = tk.Entry(ventana)
entry_precio_pedido.pack()

btn_pedido = tk.Button(ventana, text="Generar Pedido", command=registrar_pedido, bg="blue", fg="white")
btn_pedido.pack(pady=10)

# --- Sección: Consola de Resultados ---
tk.Label(ventana, text="Resultados del Servidor Java:", font=('Arial', 10, 'bold')).pack(pady=5)
text_area = tk.Text(ventana, height=6, width=55)
text_area.pack(pady=5)

# Iniciar la aplicación
ventana.mainloop()