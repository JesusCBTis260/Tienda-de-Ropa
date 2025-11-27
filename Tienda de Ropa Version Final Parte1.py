import tkinter as tk
from tkinter import messagebox, filedialog, scrolledtext
from PIL import Image, ImageTk
import os
import shutil
from datetime import datetime

ventana = tk.Tk()
ventana.title("Fashion Mx - Estilo Único")
ventana.geometry("910x780")
ventana.resizable(True, True)

COLORS = {"header_bg": "#8E44AD", "header_fg": "#FFFFFF", "menu_bg": "#F0F0F0", "menu_fg": "#333333", "content_bg": "#FFFFFF", "footer_bg": "#FF8C00", "footer_fg": "#000000", "accent": "#00FFFF"}
ventana.configure(bg=COLORS["content_bg"])

marco1 = tk.Frame(ventana, bg=COLORS["header_bg"], height=80)
marco1.pack(side=tk.TOP, fill=tk.X)
marco1.pack_propagate(False)

etiqueta1 = tk.Label(marco1, text="FASHION MX", font=("Helvetica", 28, "bold"), bg=COLORS["header_bg"], fg=COLORS["header_fg"])
etiqueta1.pack(side=tk.LEFT, padx=80)

marco2 = tk.Frame(ventana, bg=COLORS["footer_bg"], height=40)
marco2.pack(side=tk.BOTTOM, fill=tk.X)

etiqueta2 = tk.Label(marco2, text="© 2025 Fashion Mx - Todos los derechos reservados", bg=COLORS["footer_bg"], fg=COLORS["footer_fg"], font=("Arial", 10))
etiqueta2.pack(pady=10)

marco3 = tk.Frame(ventana, bg=COLORS["content_bg"])
marco3.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

marco4 = tk.Frame(ventana, bg=COLORS["menu_bg"], width=250, relief=tk.RAISED, bd=2)
menu_visible = False

productos = [{"nombre": "Pantalon", "precio": 100, "imagen": "producto1.jpg"},{"nombre": "Camisa", "precio": 120, "imagen": "producto2.jpg"},{"nombre": "Zapatos", "precio": 200, "imagen": "producto3.jpg"},{"nombre": "Gafas", "precio": 50, "imagen": "producto4.jpg"},{"nombre": "Bufanda", "precio": 25, "imagen": "producto5.jpg"}]

carrito = []
usuario_actual = None
facturas = []
contador_facturas = 1
image_cache = {}

perfil_config = {
    "foto_perfil": None,
    "modo_oscuro": False,
    "notificaciones": True,
    "idioma": "Español"
}

credenciales_usuario = {
    "cliente": "cliente123",
    "admin": "1234"
}

def cargar_imagen(nombre_archivo, ancho=None, alto=None):
    global image_cache
    key = (nombre_archivo, ancho, alto)
    if key in image_cache: return image_cache[key]
    try:
        ruta_img = os.path.join("img", nombre_archivo)
        if not os.path.exists(ruta_img): return None
        imagen = Image.open(ruta_img)
        if ancho and alto: imagen = imagen.resize((ancho, alto), Image.Resampling.LANCZOS)
        photo = ImageTk.PhotoImage(imagen)
        image_cache[key] = photo
        return photo
    except Exception as e:
        print(f"Error: {e}")
        return None

def mostrar_notificacion_temporal(mensaje, duracion=2000):
    notif = tk.Label(ventana, text=mensaje, bg="#333333", fg="white", font=("Arial", 12), padx=20, pady=10, relief=tk.RAISED)
    notif.place(relx=0.5, rely=0.9, anchor=tk.CENTER)
    ventana.after(duracion, notif.destroy)

def clear_content():
    for widget in marco3.winfo_children(): widget.destroy()

def toggle_menu():
    global menu_visible
    if menu_visible:
        marco4.place_forget()
        menu_visible = False
    else:
        marco4.place(x=0, y=80, height=ventana.winfo_height()-120)
        marco4.lift()
        menu_visible = True

def handle_menu_click(command):
    command()
    toggle_menu()

def actualizar_menu():
    for widget in marco4.winfo_children(): widget.destroy()
    total_carrito = sum(item['producto']['precio'] * item['cantidad'] for item in carrito)
    cantidad_items = sum(item['cantidad'] for item in carrito)
    texto_carrito = f"🛒 Carrito ({cantidad_items} - ${total_carrito})"
    
    if usuario_actual is None:
        tk.Button(marco4, text="Inicio", font=("Arial", 14), bg=COLORS["menu_bg"], fg=COLORS["menu_fg"], bd=0, pady=15, anchor=tk.W, padx=20, command=lambda: handle_menu_click(show_home)).pack(fill=tk.X, pady=1)
        tk.Button(marco4, text="Catálogo", font=("Arial", 14), bg=COLORS["menu_bg"], fg=COLORS["menu_fg"], bd=0, pady=15, anchor=tk.W, padx=20, command=lambda: handle_menu_click(show_catalog)).pack(fill=tk.X, pady=1)
        tk.Button(marco4, text="Contacto", font=("Arial", 14), bg=COLORS["menu_bg"], fg=COLORS["menu_fg"], bd=0, pady=15, anchor=tk.W, padx=20, command=lambda: handle_menu_click(show_contact)).pack(fill=tk.X, pady=1)
        tk.Button(marco4, text=texto_carrito, font=("Arial", 14), bg=COLORS["menu_bg"], fg=COLORS["menu_fg"], bd=0, pady=15, anchor=tk.W, padx=20, command=lambda: handle_menu_click(show_cart)).pack(fill=tk.X, pady=1)
        tk.Button(marco4, text="Login", font=("Arial", 14), bg=COLORS["accent"], fg="black", bd=0, pady=15, anchor=tk.W, padx=20, command=lambda: handle_menu_click(show_login)).pack(fill=tk.X, pady=1)
    elif usuario_actual == "cliente":
        tk.Button(marco4, text="Inicio", font=("Arial", 14), bg=COLORS["menu_bg"], fg=COLORS["menu_fg"], bd=0, pady=15, anchor=tk.W, padx=20, command=lambda: handle_menu_click(show_home)).pack(fill=tk.X, pady=1)
        tk.Button(marco4, text="Catálogo", font=("Arial", 14), bg=COLORS["menu_bg"], fg=COLORS["menu_fg"], bd=0, pady=15, anchor=tk.W, padx=20, command=lambda: handle_menu_click(show_catalog)).pack(fill=tk.X, pady=1)
        tk.Button(marco4, text="Contacto", font=("Arial", 14), bg=COLORS["menu_bg"], fg=COLORS["menu_fg"], bd=0, pady=15, anchor=tk.W, padx=20, command=lambda: handle_menu_click(show_contact)).pack(fill=tk.X, pady=1)
        tk.Button(marco4, text=texto_carrito, font=("Arial", 14), bg=COLORS["menu_bg"], fg=COLORS["menu_fg"], bd=0, pady=15, anchor=tk.W, padx=20, command=lambda: handle_menu_click(show_cart)).pack(fill=tk.X, pady=1)
        tk.Button(marco4, text="⚙️ Perfil", font=("Arial", 14), bg=COLORS["menu_bg"], fg=COLORS["menu_fg"], bd=0, pady=15, anchor=tk.W, padx=20, command=lambda: handle_menu_click(show_profile)).pack(fill=tk.X, pady=1)
        tk.Button(marco4, text="Cerrar Sesión", font=("Arial", 14), bg="red", fg="white", bd=0, pady=15, anchor=tk.W, padx=20, command=lambda: handle_menu_click(cerrar_sesion)).pack(fill=tk.X, pady=1)
    elif usuario_actual == "admin":
        tk.Button(marco4, text="Gestión Productos", font=("Arial", 14), bg=COLORS["menu_bg"], fg=COLORS["menu_fg"], bd=0, pady=15, anchor=tk.W, padx=20, command=lambda: handle_menu_click(show_products_management)).pack(fill=tk.X, pady=1)
        tk.Button(marco4, text="Cerrar Sesión", font=("Arial", 14), bg="red", fg="white", bd=0, pady=15, anchor=tk.W, padx=20, command=lambda: handle_menu_click(cerrar_sesion)).pack(fill=tk.X, pady=1)

def cerrar_sesion():
    global usuario_actual, carrito
    usuario_actual = None
    carrito = []
    actualizar_menu()
    show_home()
    mostrar_notificacion_temporal("Sesión Cerrada")

def cargar_configuracion():
    global perfil_config
    try:
        if os.path.exists("config/perfil_config.txt"):
            with open("config/perfil_config.txt", "r", encoding="utf-8") as f:
                for line in f:
                    if ":" in line:
                        key, value = line.strip().split(":", 1)
                        if key == "foto_perfil": perfil_config["foto_perfil"] = value.strip() if value.strip() != "None" else None
                        elif key == "modo_oscuro": perfil_config["modo_oscuro"] = value.strip() == "True"
                        elif key == "notificaciones": perfil_config["notificaciones"] = value.strip() == "True"
                        elif key == "idioma": perfil_config["idioma"] = value.strip()
    except: pass

def guardar_configuracion():
    try:
        if not os.path.exists("config"): os.makedirs("config")
        with open("config/perfil_config.txt", "w", encoding="utf-8") as f:
            for k, v in perfil_config.items(): f.write(f"{k}:{v}\n")
    except: pass

def aplicar_tema():
    global COLORS
    if perfil_config["modo_oscuro"]:
        COLORS = {'header_bg': '#2C3E50', 'header_fg': '#ECF0F1', 'menu_bg': '#34495E', 'menu_fg': '#ECF0F1', 'content_bg': '#1C1C1C', 'footer_bg': '#E67E22', 'footer_fg': '#ECF0F1', 'accent': '#3498DB'}
    else:
        COLORS = {'header_bg': '#8E44AD', 'header_fg': '#FFFFFF', 'menu_bg': '#F0F0F0', 'menu_fg': '#333333', 'content_bg': '#FFFFFF', 'footer_bg': '#FF8C00', 'footer_fg': '#000000', 'accent': '#00FFFF'}
    marco1.config(bg=COLORS["header_bg"])
    marco2.config(bg=COLORS["footer_bg"])
    marco3.config(bg=COLORS["content_bg"])
    marco4.config(bg=COLORS["menu_bg"])
    etiqueta1.config(bg=COLORS["header_bg"], fg=COLORS["header_fg"])
    etiqueta2.config(bg=COLORS["footer_bg"], fg=COLORS["footer_fg"])
    boton_menu.config(bg=COLORS["header_bg"], fg=COLORS["header_fg"])
    ventana.config(bg=COLORS["content_bg"])

def agregar_al_carrito(producto):
    global carrito
    encontrado = False
    for item in carrito:
        if item["producto"]["nombre"] == producto["nombre"]:
            item["cantidad"] += 1
            encontrado = True
            break
    if not encontrado: carrito.append({"producto": producto, "cantidad": 1})
    actualizar_menu()
    mostrar_notificacion_temporal(f"✅ {producto['nombre']} agregado")

def show_cart():
    clear_content()
    marco_cart = tk.Frame(marco3, bg=COLORS["content_bg"])
    marco_cart.pack(expand=True, fill=tk.BOTH, padx=20, pady=20)
    
    tk.Label(marco_cart, text="🛒 Mi Carrito de Compras", font=("Helvetica", 24, "bold"), bg=COLORS["content_bg"], fg=COLORS["header_bg"]).pack(pady=20)
    
    if len(carrito) == 0:
        tk.Label(marco_cart, text="Tu carrito está vacío", font=("Arial", 16), bg=COLORS["content_bg"], fg="#666666").pack(pady=50)
        tk.Button(marco_cart, text="Ir al Catálogo", bg=COLORS["header_bg"], fg="white", font=("Arial", 12, "bold"), padx=20, pady=10, command=show_catalog).pack(pady=10)
    else:
        text_frame = tk.Frame(marco_cart, bg=COLORS["content_bg"])
        text_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        text_widget = scrolledtext.ScrolledText(text_frame, font=("Arial", 12), height=15, wrap=tk.WORD, state=tk.DISABLED)
        text_widget.pack(fill=tk.BOTH, expand=True)
        
        text_widget.config(state=tk.NORMAL)
        text_widget.insert(tk.END, "═" * 60 + "\n")
        text_widget.insert(tk.END, "  PRODUCTOS EN TU CARRITO\n")
        text_widget.insert(tk.END, "═" * 60 + "\n\n")
        
        total = 0
        for i, item in enumerate(carrito):
            prod = item["producto"]
            cant = item["cantidad"]
            subtotal = prod["precio"] * cant
            total += subtotal
            
            text_widget.insert(tk.END, f"[{i+1}] {prod['nombre']}\n")
            text_widget.insert(tk.END, f"    Precio unitario: ${prod['precio']}\n")
            text_widget.insert(tk.END, f"    Cantidad: {cant}\n")
            text_widget.insert(tk.END, f"    Subtotal: ${subtotal}\n")
            text_widget.insert(tk.END, "-" * 60 + "\n\n")
        
        text_widget.insert(tk.END, "═" * 60 + "\n")
        text_widget.insert(tk.END, f"  TOTAL A PAGAR: ${total}\n")
        text_widget.insert(tk.END, "═" * 60 + "\n")
        text_widget.config(state=tk.DISABLED)
        
        btn_frame = tk.Frame(marco_cart, bg=COLORS["content_bg"])
        btn_frame.pack(pady=20)
        
        tk.Button(btn_frame, text="Vaciar Carrito", bg="red", fg="white", font=("Arial", 12), padx=15, pady=8, command=vaciar_carrito).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Finalizar Compra", bg="green", fg="white", font=("Arial", 12, "bold"), padx=15, pady=8, command=finalizar_compra).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Seguir Comprando", bg=COLORS["menu_bg"], fg="black", font=("Arial", 12), padx=15, pady=8, command=show_catalog).pack(side=tk.LEFT, padx=5)

def vaciar_carrito():
    global carrito
    if messagebox.askyesno("Confirmar", "¿Estás seguro de vaciar el carrito?"):
        carrito = []
        show_cart()
        actualizar_menu()
        mostrar_notificacion_temporal("Carrito vaciado")

def finalizar_compra():
    if usuario_actual is None:
        messagebox.showwarning("Iniciar Sesión", "Debes iniciar sesión como cliente para finalizar la compra")
        show_login()
    elif usuario_actual == "cliente":
        show_checkout()
    else:
        messagebox.showerror("Error", "Solo los clientes pueden realizar compras")

def show_checkout():
    global contador_facturas
    clear_content()
    marco_checkout = tk.Frame(marco3, bg=COLORS["content_bg"])
    marco_checkout.pack(expand=True, fill=tk.BOTH, padx=30, pady=20)
    
    tk.Label(marco_checkout, text="💳 Finalizar Compra", font=("Helvetica", 24, "bold"), bg=COLORS["content_bg"], fg=COLORS["header_bg"]).pack(pady=15)
    
    tk.Label(marco_checkout, text="Datos de Facturación:", font=("Arial", 14, "bold"), bg=COLORS["content_bg"]).pack(anchor=tk.W, pady=10)
    
    tk.Label(marco_checkout, text="Nombre Completo:", bg=COLORS["content_bg"], font=("Arial", 11)).pack(anchor=tk.W, padx=20)
    entrada_nombre = tk.Entry(marco_checkout, font=("Arial", 11), width=40)
    entrada_nombre.pack(padx=20, pady=5)
    
    tk.Label(marco_checkout, text="Dirección:", bg=COLORS["content_bg"], font=("Arial", 11)).pack(anchor=tk.W, padx=20)
    entrada_direccion = tk.Entry(marco_checkout, font=("Arial", 11), width=40)
    entrada_direccion.pack(padx=20, pady=5)
    
    tk.Label(marco_checkout, text="Teléfono:", bg=COLORS["content_bg"], font=("Arial", 11)).pack(anchor=tk.W, padx=20)
    entrada_telefono = tk.Entry(marco_checkout, font=("Arial", 11), width=40)
    entrada_telefono.pack(padx=20, pady=5)
    
    def procesar_compra():
        global contador_facturas, carrito, facturas
        nombre = entrada_nombre.get().strip()
        direccion = entrada_direccion.get().strip()
        telefono = entrada_telefono.get().strip()
        
        if not nombre or not direccion or not telefono:
            messagebox.showerror("Error", "Todos los campos son obligatorios")
            return
        
        total = sum(item["producto"]["precio"] * item["cantidad"] for item in carrito)
        factura = {
            "numero": f"F-{contador_facturas:05d}",
            "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "cliente": nombre,
            "direccion": direccion,
            "telefono": telefono,
            "productos": carrito.copy(),
            "total": total
        }
        facturas.append(factura)
        contador_facturas += 1
        
        try:
            if not os.path.exists("facturas"):
                os.makedirs("facturas")
            with open(os.path.join("facturas", "facturas.txt"), "a", encoding="utf-8") as f:
                f.write("=" * 70 + "\n")
                f.write(f"FACTURA: {factura['numero']}\n")
                f.write(f"Fecha: {factura['fecha']}\n")
                f.write(f"Cliente: {factura['cliente']}\n")
                f.write(f"Dirección: {factura['direccion']}\n")
                f.write(f"Teléfono: {factura['telefono']}\n")
                f.write("-" * 70 + "\n")
                f.write("PRODUCTOS:\n")
                for item in factura['productos']:
                    f.write(f"  - {item['producto']['nombre']} x{item['cantidad']} = ${item['producto']['precio'] * item['cantidad']}\n")
                f.write("-" * 70 + "\n")
                f.write(f"TOTAL: ${factura['total']}\n")
                f.write("=" * 70 + "\n\n")
        except Exception as e:
            print(f"Error al guardar factura: {e}")
        
        carrito = []
        actualizar_menu()
        mostrar_factura(factura)
    
    tk.Button(marco_checkout, text="💰 Confirmar y Pagar", bg="green", fg="white", font=("Arial", 13, "bold"), padx=30, pady=12, command=procesar_compra).pack(pady=20)
    tk.Button(marco_checkout, text="← Volver al Carrito", bg=COLORS["menu_bg"], fg="black", font=("Arial", 11), padx=20, pady=8, command=show_cart).pack()

def mostrar_factura(factura):
    clear_content()
    marco_factura = tk.Frame(marco3, bg=COLORS["content_bg"])
    marco_factura.pack(expand=True, fill=tk.BOTH, padx=30, pady=20)
    
    tk.Label(marco_factura, text="✅ ¡Compra Exitosa!", font=("Helvetica", 24, "bold"), bg=COLORS["content_bg"], fg="green").pack(pady=15)
    
    text_widget = scrolledtext.ScrolledText(marco_factura, font=("Courier", 11), height=20, wrap=tk.WORD, state=tk.DISABLED)
    text_widget.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    text_widget.config(state=tk.NORMAL)
    text_widget.insert(tk.END, "╔" + "═" * 68 + "╗\n")
    text_widget.insert(tk.END, "║" + " " * 20 + "FASHION MX" + " " * 38 + "║\n")
    text_widget.insert(tk.END, "║" + " " * 25 + "FACTURA" + " " * 36 + "║\n")
    text_widget.insert(tk.END, "╠" + "═" * 68 + "╣\n")
    text_widget.insert(tk.END, f"║ Número: {factura['numero']:<58} ║\n")
    text_widget.insert(tk.END, f"║ Fecha: {factura['fecha']:<59} ║\n")
    text_widget.insert(tk.END, "╠" + "═" * 68 + "╣\n")
    text_widget.insert(tk.END, f"║ Cliente: {factura['cliente']:<58} ║\n")
    text_widget.insert(tk.END, f"║ Dirección: {factura['direccion']:<56} ║\n")
    text_widget.insert(tk.END, f"║ Teléfono: {factura['telefono']:<57} ║\n")
    text_widget.insert(tk.END, "╠" + "═" * 68 + "╣\n")
    text_widget.insert(tk.END, "║ PRODUCTOS:" + " " * 56 + "║\n")
    text_widget.insert(tk.END, "╠" + "═" * 68 + "╣\n")
    
    for item in factura['productos']:
        nombre = item['producto']['nombre']
        cant = item['cantidad']
        precio = item['producto']['precio']
        subtotal = precio * cant
        linea = f"║ {nombre} x{cant} @ ${precio} = ${subtotal}"
        text_widget.insert(tk.END, linea + " " * (69 - len(linea)) + "║\n")
    
    text_widget.insert(tk.END, "╠" + "═" * 68 + "╣\n")
    total_linea = f"║ TOTAL: ${factura['total']}"
    text_widget.insert(tk.END, total_linea + " " * (69 - len(total_linea)) + "║\n")
    text_widget.insert(tk.END, "╚" + "═" * 68 + "╝\n")
    text_widget.insert(tk.END, "\n¡Gracias por tu compra!\n")
    text_widget.config(state=tk.DISABLED)
    
    tk.Button(marco_factura, text="Volver al Inicio", bg=COLORS["header_bg"], fg="white", font=("Arial", 12, "bold"), padx=20, pady=10, command=show_home).pack(pady=15)

def show_home():
    clear_content()
    marco_botones_top = tk.Frame(marco3, bg=COLORS["content_bg"])
    marco_botones_top.pack(side=tk.TOP, fill=tk.X, padx=20, pady=10)
    tk.Button(marco_botones_top, text="Quiénes Somos y Misión", bg=COLORS["menu_bg"], fg="black", font=("Arial", 12, "bold"), padx=15, pady=5, command=show_mision).pack(side=tk.LEFT, padx=5)
    tk.Button(marco_botones_top, text="Visión", bg=COLORS["menu_bg"], fg="black", font=("Arial", 12, "bold"), padx=15, pady=5, command=show_vision).pack(side=tk.LEFT, padx=5)
    tk.Button(marco_botones_top, text="Ver Catálogo", bg=COLORS["header_bg"], fg="white", font=("Arial", 12, "bold"), padx=15, pady=5, command=show_catalog).pack(side=tk.LEFT, padx=5)
    marco5 = tk.Frame(marco3, bg=COLORS["content_bg"])
    marco5.pack(expand=True, fill=tk.BOTH, padx=50, pady=10)
    img_banner = cargar_imagen("banner_inicio.jpg", 150, 150)
    if img_banner:
        label_banner = tk.Label(marco5, image=img_banner, bg=COLORS["content_bg"])
        label_banner.image = img_banner
        label_banner.pack(pady=10)
    tk.Label(marco5, text="¡Bienvenido a la Revolución de la Moda!", font=("Helvetica", 32, "bold"), bg=COLORS["content_bg"], fg=COLORS["header_bg"]).pack(pady=20)
    tk.Label(marco5, text="Explora las últimas tendencias con colores vibrantes y diseños únicos.", font=("Arial", 16), bg=COLORS["content_bg"], fg="#333333").pack(pady=10)
    tk.Label(marco5, text="En Fashion Mx, tu estilo es nuestra prioridad.", font=("Arial", 14, "italic"), bg=COLORS["content_bg"], fg="#555555").pack(pady=30)

def show_mision():
    clear_content()
    marco_mis = tk.Frame(marco3, bg=COLORS["content_bg"])
    marco_mis.pack(expand=True, fill=tk.BOTH, padx=20, pady=20)
    canvas = tk.Canvas(marco_mis, bg=COLORS["content_bg"], highlightthickness=0)
    scrollbar = tk.Scrollbar(marco_mis, orient="vertical", command=canvas.yview)
    frame_contenido = tk.Frame(canvas, bg=COLORS["content_bg"])
    canvas.configure(yscrollcommand=scrollbar.set)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    canvas.create_window((0, 0), window=frame_contenido, anchor="nw")
    img_mision = cargar_imagen("mision.jpg", 500, 300)
    if img_mision:
        label_img = tk.Label(frame_contenido, image=img_mision, bg=COLORS["content_bg"])
        label_img.image = img_mision
        label_img.pack(pady=10)
    tk.Label(frame_contenido, text="Quiénes Somos", font=("Helvetica", 24, "bold"), bg=COLORS["content_bg"], fg=COLORS["header_bg"]).pack(pady=(20, 10))
    tk.Label(frame_contenido, text="Somos una empresa líder en moda, dedicada a ofrecer las últimas tendencias con la mejor calidad.", font=("Arial", 14), bg=COLORS["content_bg"], fg="#333333", wraplength=700, justify=tk.LEFT).pack(pady=10, padx=30)
    tk.Label(frame_contenido, text="Misión", font=("Helvetica", 24, "bold"), bg=COLORS["content_bg"], fg=COLORS["header_bg"]).pack(pady=(20, 10))
    texto_mision = """En Fashion Mx, nuestra misión es vestir a las personas con autenticidad, estilo y confianza. 

Creamos prendas que no solo siguen las tendencias, sino que celebran la individualidad de cada cliente. 

Nos comprometemos a ofrecer moda accesible, de alta calidad y con un diseño consciente, fusionando creatividad, funcionalidad y responsabilidad social.

¿Qué nos mueve?

• Inspirar a cada persona a expresarse a través de su ropa
• Diseñar colecciones que conecten con estilos de vida reales
• Promover prácticas sostenibles en cada etapa de producción
• Fomentar una comunidad diversa, inclusiva y apasionada por la moda"""
    tk.Label(frame_contenido, text=texto_mision, font=("Arial", 13), bg=COLORS["content_bg"], fg="#333333", wraplength=700, justify=tk.LEFT).pack(pady=10, padx=30)
    frame_contenido.update_idletasks()
    canvas.configure(scrollregion=canvas.bbox("all"))
    tk.Button(marco_mis, text="← Volver al Inicio", bg=COLORS["header_bg"], fg="white", font=("Arial", 12, "bold"), padx=20, pady=8, command=show_home).pack(side=tk.BOTTOM, pady=15)

def show_vision():
    clear_content()
    marco_vis = tk.Frame(marco3, bg=COLORS["content_bg"])
    marco_vis.pack(expand=True, fill=tk.BOTH, padx=20, pady=20)
    canvas = tk.Canvas(marco_vis, bg=COLORS["content_bg"], highlightthickness=0)
    scrollbar = tk.Scrollbar(marco_vis, orient="vertical", command=canvas.yview)
    frame_contenido = tk.Frame(canvas, bg=COLORS["content_bg"])
    canvas.configure(yscrollcommand=scrollbar.set)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    canvas.create_window((0, 0), window=frame_contenido, anchor="nw")
    img_vision = cargar_imagen("vision.jpg", 500, 300)
    if img_vision:
        label_img = tk.Label(frame_contenido, image=img_vision, bg=COLORS["content_bg"])
        label_img.image = img_vision
        label_img.pack(pady=10)
    tk.Label(frame_contenido, text="Visión", font=("Helvetica", 24, "bold"), bg=COLORS["content_bg"], fg=COLORS["header_bg"]).pack(pady=(20, 10))
    texto_vision = """Ser una marca referente en el mundo de la moda que inspire autenticidad, creatividad y conciencia social. 

En Fashion Mx, soñamos con vestir al mundo con prendas que trasciendan tendencias, conecten con emociones y construyan una comunidad diversa, empoderada y apasionada por el estilo.

Nuestra visión es:

• Convertirnos en un ícono de moda sostenible y responsable
• Inspirar a millones de personas a través de nuestros diseños
• Crear una comunidad global de amantes de la moda
• Liderar la innovación en diseño y producción textil"""
    tk.Label(frame_contenido, text=texto_vision, font=("Arial", 13), bg=COLORS["content_bg"], fg="#333333", wraplength=700, justify=tk.LEFT).pack(pady=10, padx=30)
    frame_contenido.update_idletasks()
    canvas.configure(scrollregion=canvas.bbox("all"))
    tk.Button(marco_vis, text="← Volver al Inicio", bg=COLORS["header_bg"], fg="white", font=("Arial", 12, "bold"), padx=20, pady=8, command=show_home).pack(side=tk.BOTTOM, pady=15)

def show_catalog():
    clear_content()
    marco_cat = tk.Frame(marco3, bg=COLORS["content_bg"])
    marco_cat.pack(expand=True, fill=tk.BOTH, padx=20, pady=20)
    tk.Label(marco_cat, text="--- Nuestros Productos ---", font=("Helvetica", 24, "bold"), bg=COLORS["content_bg"], fg=COLORS["header_bg"]).pack(pady=20)
    canvas = tk.Canvas(marco_cat, bg=COLORS["content_bg"], highlightthickness=0)
    scrollbar = tk.Scrollbar(marco_cat, orient="vertical", command=canvas.yview)
    frame_productos = tk.Frame(canvas, bg=COLORS["content_bg"])
    canvas.configure(yscrollcommand=scrollbar.set)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    canvas.create_window((0, 0), window=frame_productos, anchor="nw")
    for i, p in enumerate(productos):
        marco_prod = tk.Frame(frame_productos, bg="white", relief=tk.RAISED, bd=2)
        marco_prod.pack(pady=10, padx=10, fill=tk.X)
        nombre_imagen = p.get("imagen", f"producto{i+1}.jpg")
        img_producto = cargar_imagen(nombre_imagen, 150, 150) if nombre_imagen else None
        if img_producto:
            label_img = tk.Label(marco_prod, image=img_producto, bg="white")
            label_img.image = img_producto
            label_img.pack(side=tk.LEFT, padx=10, pady=10)
        else:
            tk.Label(marco_prod, text="Sin\nImagen", bg="#CCCCCC", width=15, height=8, font=("Arial", 10)).pack(side=tk.LEFT, padx=10, pady=10)
        info_frame = tk.Frame(marco_prod, bg="white")
        info_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        tk.Label(info_frame, text=p['nombre'], font=("Arial", 18, "bold"), bg="white", fg=COLORS["header_bg"]).pack(anchor=tk.W, pady=5)
        tk.Label(info_frame, text=f"Precio: ${p['precio']}", font=("Arial", 16), bg="white", fg="#FF8C00").pack(anchor=tk.W, pady=5)
        tk.Button(info_frame, text="🛒 Agregar al Carrito", bg=COLORS["header_bg"], fg="white", font=("Arial", 12, "bold"), padx=15, pady=5, command=lambda prod=p: agregar_al_carrito(prod)).pack(anchor=tk.W, pady=10)
    frame_productos.update_idletasks()
    canvas.configure(scrollregion=canvas.bbox("all"))
    tk.Button(marco_cat, text="Volver al Inicio", bg=COLORS["menu_bg"], fg="black", font=("Arial", 12), command=show_home).pack(pady=20)

def show_products_management():
    clear_content()
    marco_prod = tk.Frame(marco3, bg=COLORS["content_bg"])
    marco_prod.pack(expand=True, fill=tk.BOTH, padx=20, pady=20)
    tk.Label(marco_prod, text="Gestión de Productos", font=("Helvetica", 24, "bold"), bg=COLORS["content_bg"], fg=COLORS["header_bg"]).pack(pady=10)
    marco_lista = tk.Frame(marco_prod, bg=COLORS["content_bg"])
    marco_lista.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10)
    lista_productos = tk.Listbox(marco_lista, font=("Arial", 12), width=30)
    lista_productos.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    scrollbar = tk.Scrollbar(marco_lista)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    lista_productos.config(yscrollcommand=scrollbar.set)
    scrollbar.config(command=lista_productos.yview)
    def actualizar_lista():
        lista_productos.delete(0, tk.END)
        for p in productos:
            lista_productos.insert(tk.END, f"{p['nombre']} - ${p['precio']}")
    actualizar_lista()
    marco_form = tk.Frame(marco_prod, bg=COLORS["content_bg"])
    marco_form.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10)
    tk.Label(marco_form, text="Nombre del Producto:", bg=COLORS["content_bg"], font=("Arial", 12)).pack(anchor=tk.W)
    entrada_nom = tk.Entry(marco_form, font=("Arial", 12))
    entrada_nom.pack(fill=tk.X, pady=5)
    tk.Label(marco_form, text="Precio:", bg=COLORS["content_bg"], font=("Arial", 12)).pack(anchor=tk.W)
    entrada_prec = tk.Entry(marco_form, font=("Arial", 12))
    entrada_prec.pack(fill=tk.X, pady=5)
    tk.Label(marco_form, text="Imagen del Producto:", bg=COLORS["content_bg"], font=("Arial", 12)).pack(anchor=tk.W, pady=(10, 5))
    frame_preview = tk.Frame(marco_form, bg="#DDDDDD", width=120, height=120)
    frame_preview.pack(pady=5)
    frame_preview.pack_propagate(False)
    label_preview = tk.Label(frame_preview, text="Sin imagen", bg="#DDDDDD", font=("Arial", 10))
    label_preview.pack(expand=True)
    imagen_seleccionada = {"ruta": None, "nombre": None}
    def seleccionar_imagen():
        archivo = filedialog.askopenfilename(title="Seleccionar imagen del producto", filetypes=[("Imágenes", "*.jpg *.jpeg *.png *.gif *.bmp"), ("Todos los archivos", "*.*")])
        if archivo:
            try:
                img = Image.open(archivo)
                img_preview = img.resize((100, 100), Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(img_preview)
                label_preview.config(image=photo, text="")
                label_preview.image = photo
                imagen_seleccionada["ruta"] = archivo
                imagen_seleccionada["nombre"] = os.path.basename(archivo)
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo cargar la imagen: {e}")
    tk.Button(marco_form, text="📁 Seleccionar Imagen", bg=COLORS["menu_bg"], font=("Arial", 10), command=seleccionar_imagen).pack(pady=5)
    def agregar_producto():
        nombre = entrada_nom.get()
        precio = entrada_prec.get()
        if nombre and precio:
            try:
                precio_num = int(precio)
                numero_producto = len(productos) + 1
                nombre_imagen = f"producto{numero_producto}.jpg"
                if imagen_seleccionada["ruta"]:
                    try:
                        if not os.path.exists("img"):
                            os.makedirs("img")
                        destino = os.path.join("img", nombre_imagen)
                        shutil.copy2(imagen_seleccionada["ruta"], destino)
                    except Exception as e:
                        messagebox.showerror("Error", f"No se pudo guardar la imagen: {e}")
                        nombre_imagen = None
                else:
                    nombre_imagen = None
                productos.append({"nombre": nombre, "precio": precio_num, "imagen": nombre_imagen})
                actualizar_lista()
                entrada_nom.delete(0, tk.END)
                entrada_prec.delete(0, tk.END)
                label_preview.config(image="", text="Sin imagen")
                label_preview.image = None
                imagen_seleccionada["ruta"] = None
                imagen_seleccionada["nombre"] = None
            except ValueError:
                messagebox.showerror("Error", "El precio debe ser un número")
        else:
            messagebox.showerror("Error", "Nombre y precio son obligatorios")
    def eliminar_producto():
        seleccion = lista_productos.curselection()
        if seleccion:
            index = seleccion[0]
            del productos[index]
            actualizar_lista()
        else:
            messagebox.showwarning("Advertencia", "Selecciona un producto para eliminar")
    tk.Button(marco_form, text="Agregar", bg=COLORS["menu_bg"], command=agregar_producto).pack(fill=tk.X, pady=5)
    tk.Button(marco_form, text="Eliminar", bg="red", fg="white", command=eliminar_producto).pack(fill=tk.X, pady=5)

def verify_login(user_entry, pass_entry):
    global usuario_actual
    usuario = user_entry.get()
    contrasena = pass_entry.get()
    if usuario == "admin" and contrasena == "1234":
        usuario_actual = "admin"
        actualizar_menu()
        messagebox.showinfo("Éxito", "Bienvenido Administrador")
        show_products_management()
    elif usuario == "cliente" and contrasena == "cliente123":
        usuario_actual = "cliente"
        actualizar_menu()
        messagebox.showinfo("Éxito", "Bienvenido Cliente")
        show_home()
    else:
        messagebox.showerror("Error", "Usuario o contraseña incorrectos")

def show_login():
    clear_content()
    marco7 = tk.Frame(marco3, bg=COLORS["content_bg"])
    marco7.pack(expand=True)
    tk.Label(marco7, text="Iniciar Sesión", font=("Helvetica", 24, "bold"), bg=COLORS["content_bg"], fg=COLORS["header_bg"]).pack(pady=20)
    tk.Label(marco7, text="Usuario:", bg=COLORS["content_bg"], font=("Arial", 12)).pack(anchor=tk.W)
    entrada1 = tk.Entry(marco7, font=("Arial", 12), width=30)
    entrada1.pack(pady=5)
    tk.Label(marco7, text="Contraseña:", bg=COLORS["content_bg"], font=("Arial", 12)).pack(anchor=tk.W)
    entrada2 = tk.Entry(marco7, font=("Arial", 12), width=30, show="*")
    entrada2.pack(pady=5)
    tk.Button(marco7, text="Entrar", bg=COLORS["header_bg"], fg="white", font=("Arial", 12, "bold"), padx=20, pady=5, bd=0, command=lambda: verify_login(entrada1, entrada2)).pack(pady=20)
    tk.Label(marco7, text="Usuarios de prueba:", font=("Arial", 10, "italic"), bg=COLORS["content_bg"], fg="#666666").pack(pady=(20, 5))
    tk.Label(marco7, text="Admin: admin / 1234", font=("Arial", 9), bg=COLORS["content_bg"], fg="#666666").pack()
    tk.Label(marco7, text="Cliente: cliente / cliente123", font=("Arial", 9), bg=COLORS["content_bg"], fg="#666666").pack()

def show_contact():
    clear_content()
    marco8 = tk.Frame(marco3, bg=COLORS["content_bg"])
    marco8.pack(expand=True, padx=50, pady=30)
    tk.Label(marco8, text="Contáctanos", font=("Helvetica", 24, "bold"), bg=COLORS["content_bg"], fg=COLORS["header_bg"]).pack(pady=20)
    tk.Label(marco8, text="¿Tienes alguna pregunta o comentario? ¡Nos encantaría escucharte!", font=("Arial", 11, "italic"), bg=COLORS["content_bg"], fg="#666666").pack(pady=(0, 20))
    tk.Label(marco8, text="Nombre Completo: *", bg=COLORS["content_bg"], font=("Arial", 12, "bold")).pack(anchor=tk.W, padx=20)
    entrada3 = tk.Entry(marco8, font=("Arial", 12), width=40, relief=tk.SOLID, bd=1)
    entrada3.pack(pady=5, padx=20)
    tk.Label(marco8, text="Correo Electrónico: *", bg=COLORS["content_bg"], font=("Arial", 12, "bold")).pack(anchor=tk.W, padx=20, pady=(10, 0))
    entrada_email = tk.Entry(marco8, font=("Arial", 12), width=40, relief=tk.SOLID, bd=1)
    entrada_email.pack(pady=5, padx=20)
    tk.Label(marco8, text="Mensaje: *", bg=COLORS["content_bg"], font=("Arial", 12, "bold")).pack(anchor=tk.W, padx=20, pady=(10, 0))
    texto1 = tk.Text(marco8, font=("Arial", 12), width=40, height=6, relief=tk.SOLID, bd=1, wrap=tk.WORD)
    texto1.pack(pady=5, padx=20)
    def enviar_mensaje():
        nombre = entrada3.get().strip()
        email = entrada_email.get().strip()
        mensaje = texto1.get("1.0", tk.END).strip()
        if not nombre or not email or not mensaje:
            messagebox.showerror("Error", "Todos los campos son obligatorios")
            return
        try:
            if not os.path.exists("mensajes"):
                os.makedirs("mensajes")
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            with open(os.path.join("mensajes", "contactos.txt"), "a", encoding="utf-8") as archivo:
                archivo.write("=" * 60 + "\n")
                archivo.write(f"Fecha: {timestamp}\n")
                archivo.write(f"Nombre: {nombre}\n")
                archivo.write(f"Email: {email}\n")
                archivo.write(f"Mensaje:\n{mensaje}\n")
                archivo.write("=" * 60 + "\n\n")
            messagebox.showinfo("¡Mensaje Enviado!", f"¡Gracias {nombre.split()[0]}!\n\nTu mensaje ha sido enviado exitosamente.")
            entrada3.delete(0, tk.END)
            entrada_email.delete(0, tk.END)
            texto1.delete("1.0", tk.END)
        except Exception as e:
            messagebox.showerror("Error", f"Hubo un problema al enviar el mensaje:\n{e}")
    tk.Button(marco8, text="📧 Enviar Mensaje", bg=COLORS["header_bg"], fg="white", font=("Arial", 12, "bold"), padx=30, pady=10, bd=0, command=enviar_mensaje).pack(pady=20)
    tk.Button(marco8, text="← Volver al Inicio", bg=COLORS["menu_bg"], fg="black", font=("Arial", 10), padx=15, pady=5, command=show_home).pack(pady=10)

def cambiar_foto_perfil():
    archivo = filedialog.askopenfilename(
        title="Seleccionar foto de perfil",
        filetypes=[("Imágenes", "*.jpg *.jpeg *.png *.gif *.bmp"), ("Todos los archivos", "*.*")]
    )
    if archivo:
        try:
            if not os.path.exists("img/perfiles"):
                os.makedirs("img/perfiles")
            extension = os.path.splitext(archivo)[1]
            nombre_destino = f"perfil_{usuario_actual}{extension}"
            destino = os.path.join("img/perfiles", nombre_destino)
            shutil.copy2(archivo, destino)
            perfil_config["foto_perfil"] = nombre_destino
            guardar_configuracion()
            messagebox.showinfo("Éxito", "Foto de perfil actualizada correctamente")
            show_profile()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo actualizar la foto de perfil: {e}")

def mostrar_cambiar_contrasena():
    ventana_pass = tk.Toplevel(ventana)
    ventana_pass.title("Cambiar Contraseña")
    ventana_pass.geometry("450x350")
    ventana_pass.configure(bg=COLORS["content_bg"])
    ventana_pass.transient(ventana)
    ventana_pass.grab_set()
    tk.Label(ventana_pass, text="🔐 Cambiar Contraseña", font=("Helvetica", 18, "bold"), bg=COLORS["content_bg"], fg=COLORS["header_bg"]).pack(pady=20)
    tk.Label(ventana_pass, text="Contraseña Actual:", bg=COLORS["content_bg"], font=("Arial", 11)).pack(anchor=tk.W, padx=30, pady=(10, 0))
    entrada_actual = tk.Entry(ventana_pass, font=("Arial", 11), width=35, show="*")
    entrada_actual.pack(padx=30, pady=5)
    tk.Label(ventana_pass, text="Nueva Contraseña:", bg=COLORS["content_bg"], font=("Arial", 11)).pack(anchor=tk.W, padx=30, pady=(10, 0))
    entrada_nueva = tk.Entry(ventana_pass, font=("Arial", 11), width=35, show="*")
    entrada_nueva.pack(padx=30, pady=5)
    tk.Label(ventana_pass, text="Confirmar Nueva Contraseña:", bg=COLORS["content_bg"], font=("Arial", 11)).pack(anchor=tk.W, padx=30, pady=(10, 0))
    entrada_confirmar = tk.Entry(ventana_pass, font=("Arial", 11), width=35, show="*")
    entrada_confirmar.pack(padx=30, pady=5)
    def confirmar_cambio():
        actual = entrada_actual.get()
        nueva = entrada_nueva.get()
        confirmar = entrada_confirmar.get()
        if not actual or not nueva or not confirmar:
            messagebox.showerror("Error", "Todos los campos son obligatorios")
            return
        if credenciales_usuario.get(usuario_actual) != actual:
            messagebox.showerror("Error", "La contraseña actual es incorrecta")
            return
        if len(nueva) < 6:
            messagebox.showerror("Error", "La nueva contraseña debe tener al menos 6 caracteres")
            return
        if nueva != confirmar:
            messagebox.showerror("Error", "Las contraseñas nuevas no coinciden")
            return
        credenciales_usuario[usuario_actual] = nueva
        messagebox.showinfo("Éxito", "Contraseña cambiada correctamente")
        ventana_pass.destroy()
    btn_frame = tk.Frame(ventana_pass, bg=COLORS["content_bg"])
    btn_frame.pack(pady=20)
    tk.Button(btn_frame, text="✓ Confirmar", bg="green", fg="white", font=("Arial", 11, "bold"), padx=20, pady=8, command=confirmar_cambio).pack(side=tk.LEFT, padx=5)
    tk.Button(btn_frame, text="✗ Cancelar", bg="red", fg="white", font=("Arial", 11), padx=20, pady=8, command=ventana_pass.destroy).pack(side=tk.LEFT, padx=5)

def mostrar_notificaciones():
    ventana_notif = tk.Toplevel(ventana)
    ventana_notif.title("Preferencias de Notificaciones")
    ventana_notif.geometry("450x350")
    ventana_notif.configure(bg=COLORS["content_bg"])
    ventana_notif.transient(ventana)
    ventana_notif.grab_set()
    tk.Label(ventana_notif, text="🔔 Notificaciones", font=("Helvetica", 18, "bold"), bg=COLORS["content_bg"], fg=COLORS["header_bg"]).pack(pady=20)
    var_notif = tk.BooleanVar(value=perfil_config["notificaciones"])
    frame_opciones = tk.Frame(ventana_notif, bg=COLORS["content_bg"])
    frame_opciones.pack(pady=20, padx=30, fill=tk.BOTH, expand=True)
    tk.Checkbutton(frame_opciones, text="Recibir notificaciones de nuevos productos", variable=var_notif, bg=COLORS["content_bg"], font=("Arial", 11), selectcolor=COLORS["menu_bg"]).pack(anchor=tk.W, pady=10)
    tk.Label(frame_opciones, text="Las notificaciones te mantendrán informado sobre:", bg=COLORS["content_bg"], font=("Arial", 10, "italic")).pack(anchor=tk.W, pady=(20, 5))
    tk.Label(frame_opciones, text="• Nuevos productos en el catálogo", bg=COLORS["content_bg"], font=("Arial", 9)).pack(anchor=tk.W, padx=20)
    tk.Label(frame_opciones, text="• Ofertas y promociones especiales", bg=COLORS["content_bg"], font=("Arial", 9)).pack(anchor=tk.W, padx=20)
    tk.Label(frame_opciones, text="• Estado de tus pedidos", bg=COLORS["content_bg"], font=("Arial", 9)).pack(anchor=tk.W, padx=20)
    def guardar_notif():
        perfil_config["notificaciones"] = var_notif.get()
        guardar_configuracion()
        messagebox.showinfo("Éxito", "Preferencias de notificaciones guardadas")
        ventana_notif.destroy()
    btn_frame = tk.Frame(ventana_notif, bg=COLORS["content_bg"])
    btn_frame.pack(pady=15)
    tk.Button(btn_frame, text="💾 Guardar", bg=COLORS["header_bg"], fg="white", font=("Arial", 11, "bold"), padx=25, pady=8, command=guardar_notif).pack(side=tk.LEFT, padx=5)
    tk.Button(btn_frame, text="Cancelar", bg=COLORS["menu_bg"], fg="black", font=("Arial", 11), padx=25, pady=8, command=ventana_notif.destroy).pack(side=tk.LEFT, padx=5)

def mostrar_idioma():
    ventana_idioma = tk.Toplevel(ventana)
    ventana_idioma.title("Configuración de Idioma")
    ventana_idioma.geometry("400x350")
    ventana_idioma.configure(bg=COLORS["content_bg"])
    ventana_idioma.transient(ventana)
    ventana_idioma.grab_set()
    tk.Label(ventana_idioma, text="🌐 Idioma", font=("Helvetica", 18, "bold"), bg=COLORS["content_bg"], fg=COLORS["header_bg"]).pack(pady=20)
    var_idioma = tk.StringVar(value=perfil_config["idioma"])
    frame_opciones = tk.Frame(ventana_idioma, bg=COLORS["content_bg"])
    frame_opciones.pack(pady=20, padx=30)
    idiomas = ["Español", "English", "Français", "Português"]
    for idioma in idiomas:
        tk.Radiobutton(frame_opciones, text=idioma, variable=var_idioma, value=idioma, bg=COLORS["content_bg"], font=("Arial", 12), selectcolor=COLORS["menu_bg"]).pack(anchor=tk.W, pady=8)
    def guardar_idioma():
        perfil_config["idioma"] = var_idioma.get()
        guardar_configuracion()
        messagebox.showinfo("Éxito", f"Idioma cambiado a {var_idioma.get()}\n(La interfaz se actualizará en la próxima sesión)")
        ventana_idioma.destroy()
    btn_frame = tk.Frame(ventana_idioma, bg=COLORS["content_bg"])
    btn_frame.pack(pady=15)
    tk.Button(btn_frame, text="💾 Guardar", bg=COLORS["header_bg"], fg="white", font=("Arial", 11, "bold"), padx=25, pady=8, command=guardar_idioma).pack(side=tk.LEFT, padx=5)
    tk.Button(btn_frame, text="Cancelar", bg=COLORS["menu_bg"], fg="black", font=("Arial", 11), padx=25, pady=8, command=ventana_idioma.destroy).pack(side=tk.LEFT, padx=5)

def show_profile():
    clear_content()
    marco9 = tk.Frame(marco3, bg=COLORS["content_bg"])
    marco9.pack(expand=True, fill=tk.BOTH, padx=40, pady=20)
    tk.Label(marco9, text="⚙️ Configuración de Perfil", font=("Helvetica", 24, "bold"), bg=COLORS["content_bg"], fg=COLORS["header_bg"]).pack(pady=10)
    tk.Label(marco9, text=f"Usuario: {usuario_actual}", font=("Arial", 14, "bold"), bg=COLORS["content_bg"]).pack(pady=5)
    text_frame = tk.Frame(marco9, bg=COLORS["content_bg"])
    text_frame.pack(fill=tk.BOTH, expand=True, pady=10)
    text_widget = scrolledtext.ScrolledText(text_frame, font=("Arial", 12), height=15, wrap=tk.WORD, bd=0, bg=COLORS["content_bg"], cursor="arrow")
    text_widget.pack(fill=tk.BOTH, expand=True)
    def crear_seccion(titulo, descripcion, texto_boton, comando, icono_boton=""):
        text_widget.insert(tk.END, "\n", "espacio")
        text_widget.insert(tk.END, f"  {titulo}\n", "titulo")
        text_widget.insert(tk.END, f"  {descripcion}\n", "descripcion")
        text_widget.insert(tk.END, "\n")
        btn = tk.Button(text_widget, text=f"{icono_boton} {texto_boton}", bg=COLORS["header_bg"], fg="white", font=("Arial", 11, "bold"), padx=20, pady=8, cursor="hand2", command=comando)
        text_widget.window_create(tk.END, window=btn, padx=30)
        text_widget.insert(tk.END, "\n\n", "separador")
        text_widget.insert(tk.END, "─" * 60 + "\n", "linea")
    text_widget.tag_config("titulo", font=("Helvetica", 16, "bold"), foreground=COLORS["header_bg"])
    text_widget.tag_config("descripcion", font=("Arial", 11), foreground="#666666")
    text_widget.tag_config("linea", foreground="#CCCCCC", justify="center")
    text_widget.tag_config("espacio", font=("Arial", 5))
    text_widget.insert(tk.END, "\n  Foto de Perfil\n", "titulo")
    frame_foto_container = tk.Frame(text_widget, bg=COLORS["content_bg"])
    if perfil_config["foto_perfil"] and os.path.exists(os.path.join("img/perfiles", perfil_config["foto_perfil"])):
        img_perfil = cargar_imagen(f"perfiles/{perfil_config['foto_perfil']}", 100, 100)
        if img_perfil:
            lbl = tk.Label(frame_foto_container, image=img_perfil, bg=COLORS["content_bg"])
            lbl.image = img_perfil
            lbl.pack()
    else:
        tk.Label(frame_foto_container, text="👤", font=("Arial", 40), bg=COLORS["content_bg"]).pack()
    text_widget.window_create(tk.END, window=frame_foto_container, padx=30)
    text_widget.insert(tk.END, "\n")
    btn_foto = tk.Button(text_widget, text="📷 Cambiar Foto", bg=COLORS["menu_bg"], fg="black", font=("Arial", 10), command=cambiar_foto_perfil)
    text_widget.window_create(tk.END, window=btn_foto, padx=30, pady=5)
    text_widget.insert(tk.END, "\n\n")
    text_widget.insert(tk.END, "─" * 60 + "\n", "linea")
    crear_seccion("Seguridad", "Actualiza tu contraseña periódicamente para mantener tu cuenta segura.", "Cambiar Contraseña", mostrar_cambiar_contrasena, "🔐")
    estado_modo = "Desactivar" if perfil_config["modo_oscuro"] else "Activar"
    icono_modo = "☀️" if perfil_config["modo_oscuro"] else "🌙"
    def toggle_modo_wrapper():
        perfil_config["modo_oscuro"] = not perfil_config["modo_oscuro"]
        guardar_configuracion()
        aplicar_tema()
        actualizar_menu()
        show_profile()
    crear_seccion("Apariencia", f"Cambia el tema de la aplicación. Actualmente: {'Oscuro' if perfil_config['modo_oscuro'] else 'Claro'}", f"{estado_modo} Modo Oscuro", toggle_modo_wrapper, icono_modo)
    crear_seccion("Notificaciones", "Gestiona las alertas de productos y ofertas.", "Configurar Notificaciones", mostrar_notificaciones, "🔔")
    crear_seccion("Idioma", f"Idioma actual: {perfil_config['idioma']}", "Cambiar Idioma", mostrar_idioma, "🌐")
    text_widget.configure(state=tk.DISABLED)
    tk.Button(marco9, text="← Volver al Inicio", bg=COLORS["menu_bg"], fg="black", font=("Arial", 11, "bold"), padx=20, pady=10, command=show_home).pack(pady=10)

boton_menu = tk.Button(marco1, text="☰", font=("Arial", 24, "bold"), bg=COLORS["header_bg"], fg=COLORS["header_fg"], activebackground=COLORS["accent"], bd=0, command=toggle_menu)
boton_menu.place(x=15, y=15)

cargar_configuracion()
aplicar_tema()
actualizar_menu()
show_home()
ventana.mainloop()
