import tkinter as tk
from tkinter import scrolledtext
from PIL import Image, ImageTk
import os

ventana = tk.Tk()
ventana.title("Fashion Mx - Estilo Único")
ventana.geometry("910x780")
ventana.resizable(True, True)

COLORS = {"header_bg": "#8E44AD", "header_fg": "#FFFFFF", "menu_bg": "#F0F0F0", "menu_fg": "#333333", "content_bg": "#FFFFFF", "footer_bg": "#FF8C00", "footer_fg": "#000000", "accent": "#00FFFF"}
ventana.configure(bg=COLORS["content_bg"])

# Header
marco1 = tk.Frame(ventana, bg=COLORS["header_bg"], height=80)
marco1.pack(side=tk.TOP, fill=tk.X)
marco1.pack_propagate(False)

etiqueta1 = tk.Label(marco1, text="FASHION MX", font=("Helvetica", 28, "bold"), bg=COLORS["header_bg"], fg=COLORS["header_fg"])
etiqueta1.pack(side=tk.LEFT, padx=80)

# Footer
marco2 = tk.Frame(ventana, bg=COLORS["footer_bg"], height=40)
marco2.pack(side=tk.BOTTOM, fill=tk.X)

etiqueta2 = tk.Label(marco2, text="© 2025 Fashion Mx - Todos los derechos reservados", bg=COLORS["footer_bg"], fg=COLORS["footer_fg"], font=("Arial", 10))
etiqueta2.pack(pady=10)

# Content Area
marco3 = tk.Frame(ventana, bg=COLORS["content_bg"])
marco3.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

# Hamburger Menu
marco4 = tk.Frame(ventana, bg=COLORS["menu_bg"], width=250, relief=tk.RAISED, bd=2)
menu_visible = False

# Product data
productos = [
    {"nombre": "Pantalon", "precio": 100, "imagen": "producto1.jpg"},
    {"nombre": "Camisa", "precio": 120, "imagen": "producto2.jpg"},
    {"nombre": "Zapatos", "precio": 200, "imagen": "producto3.jpg"},
    {"nombre": "Gafas", "precio": 50, "imagen": "producto4.jpg"},
    {"nombre": "Bufanda", "precio": 25, "imagen": "producto5.jpg"}
]

image_cache = {}

# Image loading function
def cargar_imagen(nombre_archivo, ancho=None, alto=None):
    global image_cache
    key = (nombre_archivo, ancho, alto)
    if key in image_cache: 
        return image_cache[key]
    try:
        ruta_img = os.path.join("img", nombre_archivo)
        if not os.path.exists(ruta_img): 
            return None
        imagen = Image.open(ruta_img)
        if ancho and alto: 
            imagen = imagen.resize((ancho, alto), Image.Resampling.LANCZOS)
        photo = ImageTk.PhotoImage(imagen)
        image_cache[key] = photo
        return photo
    except Exception as e:
        print(f"Error: {e}")
        return None

# Clear content area
def clear_content():
    for widget in marco3.winfo_children(): 
        widget.destroy()

# Toggle hamburger menu
def toggle_menu():
    global menu_visible
    if menu_visible:
        marco4.place_forget()
        menu_visible = False
    else:
        marco4.place(x=0, y=80, height=ventana.winfo_height()-120)
        marco4.lift()
        menu_visible = True

# Handle menu click
def handle_menu_click(command):
    command()
    toggle_menu()

# Update menu buttons
def actualizar_menu():
    for widget in marco4.winfo_children(): 
        widget.destroy()
    
    tk.Button(marco4, text="Inicio", font=("Arial", 14), bg=COLORS["menu_bg"], fg=COLORS["menu_fg"], bd=0, pady=15, anchor=tk.W, padx=20, command=lambda: handle_menu_click(show_home)).pack(fill=tk.X, pady=1)
    tk.Button(marco4, text="Catálogo", font=("Arial", 14), bg=COLORS["menu_bg"], fg=COLORS["menu_fg"], bd=0, pady=15, anchor=tk.W, padx=20, command=lambda: handle_menu_click(show_catalog)).pack(fill=tk.X, pady=1)
    tk.Button(marco4, text="Misión", font=("Arial", 14), bg=COLORS["menu_bg"], fg=COLORS["menu_fg"], bd=0, pady=15, anchor=tk.W, padx=20, command=lambda: handle_menu_click(show_mision)).pack(fill=tk.X, pady=1)
    tk.Button(marco4, text="Visión", font=("Arial", 14), bg=COLORS["menu_bg"], fg=COLORS["menu_fg"], bd=0, pady=15, anchor=tk.W, padx=20, command=lambda: handle_menu_click(show_vision)).pack(fill=tk.X, pady=1)
    tk.Button(marco4, text="Contacto", font=("Arial", 14), bg=COLORS["menu_bg"], fg=COLORS["menu_fg"], bd=0, pady=15, anchor=tk.W, padx=20, command=lambda: handle_menu_click(show_contact)).pack(fill=tk.X, pady=1)

# ========================
# WINDOW DESIGNS
# ========================

def show_home():
    """Home/Inicio window design"""
    clear_content()
    
    # Top buttons
    marco_botones_top = tk.Frame(marco3, bg=COLORS["content_bg"])
    marco_botones_top.pack(side=tk.TOP, fill=tk.X, padx=20, pady=10)
    tk.Button(marco_botones_top, text="Quiénes Somos y Misión", bg=COLORS["menu_bg"], fg="black", font=("Arial", 12, "bold"), padx=15, pady=5, command=show_mision).pack(side=tk.LEFT, padx=5)
    tk.Button(marco_botones_top, text="Visión", bg=COLORS["menu_bg"], fg="black", font=("Arial", 12, "bold"), padx=15, pady=5, command=show_vision).pack(side=tk.LEFT, padx=5)
    tk.Button(marco_botones_top, text="Ver Catálogo", bg=COLORS["header_bg"], fg="white", font=("Arial", 12, "bold"), padx=15, pady=5, command=show_catalog).pack(side=tk.LEFT, padx=5)
    
    # Main content
    marco5 = tk.Frame(marco3, bg=COLORS["content_bg"])
    marco5.pack(expand=True, fill=tk.BOTH, padx=50, pady=10)
    
    # Banner image
    img_banner = cargar_imagen("banner_inicio.jpg", 150, 150)
    if img_banner:
        label_banner = tk.Label(marco5, image=img_banner, bg=COLORS["content_bg"])
        label_banner.image = img_banner
        label_banner.pack(pady=10)
    
    # Welcome text
    tk.Label(marco5, text="¡Bienvenido a la Revolución de la Moda!", font=("Helvetica", 32, "bold"), bg=COLORS["content_bg"], fg=COLORS["header_bg"]).pack(pady=20)
    tk.Label(marco5, text="Explora las últimas tendencias con colores vibrantes y diseños únicos.", font=("Arial", 16), bg=COLORS["content_bg"], fg="#333333").pack(pady=10)
    tk.Label(marco5, text="En Fashion Mx, tu estilo es nuestra prioridad.", font=("Arial", 14, "italic"), bg=COLORS["content_bg"], fg="#555555").pack(pady=30)

def show_mision():
    """Mission window design"""
    clear_content()
    
    marco_mis = tk.Frame(marco3, bg=COLORS["content_bg"])
    marco_mis.pack(expand=True, fill=tk.BOTH, padx=20, pady=20)
    
    # Scrollable canvas
    canvas = tk.Canvas(marco_mis, bg=COLORS["content_bg"], highlightthickness=0)
    scrollbar = tk.Scrollbar(marco_mis, orient="vertical", command=canvas.yview)
    frame_contenido = tk.Frame(canvas, bg=COLORS["content_bg"])
    canvas.configure(yscrollcommand=scrollbar.set)
    
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    canvas.create_window((0, 0), window=frame_contenido, anchor="nw")
    
    # Mission image
    img_mision = cargar_imagen("mision.jpg", 500, 300)
    if img_mision:
        label_img = tk.Label(frame_contenido, image=img_mision, bg=COLORS["content_bg"])
        label_img.image = img_mision
        label_img.pack(pady=10)
    
    # Content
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
    
    # Back button
    tk.Button(marco_mis, text="← Volver al Inicio", bg=COLORS["header_bg"], fg="white", font=("Arial", 12, "bold"), padx=20, pady=8, command=show_home).pack(side=tk.BOTTOM, pady=15)

def show_vision():
    """Vision window design"""
    clear_content()
    
    marco_vis = tk.Frame(marco3, bg=COLORS["content_bg"])
    marco_vis.pack(expand=True, fill=tk.BOTH, padx=20, pady=20)
    
    # Scrollable canvas
    canvas = tk.Canvas(marco_vis, bg=COLORS["content_bg"], highlightthickness=0)
    scrollbar = tk.Scrollbar(marco_vis, orient="vertical", command=canvas.yview)
    frame_contenido = tk.Frame(canvas, bg=COLORS["content_bg"])
    canvas.configure(yscrollcommand=scrollbar.set)
    
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    canvas.create_window((0, 0), window=frame_contenido, anchor="nw")
    
    # Vision image
    img_vision = cargar_imagen("vision.jpg", 500, 300)
    if img_vision:
        label_img = tk.Label(frame_contenido, image=img_vision, bg=COLORS["content_bg"])
        label_img.image = img_vision
        label_img.pack(pady=10)
    
    # Content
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
    
    # Back button
    tk.Button(marco_vis, text="← Volver al Inicio", bg=COLORS["header_bg"], fg="white", font=("Arial", 12, "bold"), padx=20, pady=8, command=show_home).pack(side=tk.BOTTOM, pady=15)

def show_catalog():
    """Catalog window design"""
    clear_content()
    
    marco_cat = tk.Frame(marco3, bg=COLORS["content_bg"])
    marco_cat.pack(expand=True, fill=tk.BOTH, padx=20, pady=20)
    
    # Title
    tk.Label(marco_cat, text="--- Nuestros Productos ---", font=("Helvetica", 24, "bold"), bg=COLORS["content_bg"], fg=COLORS["header_bg"]).pack(pady=20)
    
    # Scrollable canvas
    canvas = tk.Canvas(marco_cat, bg=COLORS["content_bg"], highlightthickness=0)
    scrollbar = tk.Scrollbar(marco_cat, orient="vertical", command=canvas.yview)
    frame_productos = tk.Frame(canvas, bg=COLORS["content_bg"])
    canvas.configure(yscrollcommand=scrollbar.set)
    
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    canvas.create_window((0, 0), window=frame_productos, anchor="nw")
    
    # Display products
    for i, p in enumerate(productos):
        marco_prod = tk.Frame(frame_productos, bg="white", relief=tk.RAISED, bd=2)
        marco_prod.pack(pady=10, padx=10, fill=tk.X)
        
        # Product image
        nombre_imagen = p.get("imagen", f"producto{i+1}.jpg")
        img_producto = cargar_imagen(nombre_imagen, 150, 150) if nombre_imagen else None
        
        if img_producto:
            label_img = tk.Label(marco_prod, image=img_producto, bg="white")
            label_img.image = img_producto
            label_img.pack(side=tk.LEFT, padx=10, pady=10)
        else:
            tk.Label(marco_prod, text="Sin\nImagen", bg="#CCCCCC", width=15, height=8, font=("Arial", 10)).pack(side=tk.LEFT, padx=10, pady=10)
        
        # Product info
        info_frame = tk.Frame(marco_prod, bg="white")
        info_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        tk.Label(info_frame, text=p['nombre'], font=("Arial", 18, "bold"), bg="white", fg=COLORS["header_bg"]).pack(anchor=tk.W, pady=5)
        tk.Label(info_frame, text=f"Precio: ${p['precio']}", font=("Arial", 16), bg="white", fg="#FF8C00").pack(anchor=tk.W, pady=5)
        
        # Product button (no functionality)
        tk.Button(info_frame, text="🛒 Ver Producto", bg=COLORS["header_bg"], fg="white", font=("Arial", 12, "bold"), padx=15, pady=5).pack(anchor=tk.W, pady=10)
    
    frame_productos.update_idletasks()
    canvas.configure(scrollregion=canvas.bbox("all"))
    
    # Back button
    tk.Button(marco_cat, text="Volver al Inicio", bg=COLORS["menu_bg"], fg="black", font=("Arial", 12), command=show_home).pack(pady=20)

def show_contact():
    """Contact window design"""
    clear_content()
    
    marco8 = tk.Frame(marco3, bg=COLORS["content_bg"])
    marco8.pack(expand=True, padx=50, pady=30)
    
    # Title
    tk.Label(marco8, text="Contáctanos", font=("Helvetica", 24, "bold"), bg=COLORS["content_bg"], fg=COLORS["header_bg"]).pack(pady=20)
    tk.Label(marco8, text="¿Tienes alguna pregunta o comentario? ¡Nos encantaría escucharte!", font=("Arial", 11, "italic"), bg=COLORS["content_bg"], fg="#666666").pack(pady=(0, 20))
    
    # Form fields
    tk.Label(marco8, text="Nombre Completo: *", bg=COLORS["content_bg"], font=("Arial", 12, "bold")).pack(anchor=tk.W, padx=20)
    entrada3 = tk.Entry(marco8, font=("Arial", 12), width=40, relief=tk.SOLID, bd=1)
    entrada3.pack(pady=5, padx=20)
    
    tk.Label(marco8, text="Correo Electrónico: *", bg=COLORS["content_bg"], font=("Arial", 12, "bold")).pack(anchor=tk.W, padx=20, pady=(10, 0))
    entrada_email = tk.Entry(marco8, font=("Arial", 12), width=40, relief=tk.SOLID, bd=1)
    entrada_email.pack(pady=5, padx=20)
    
    tk.Label(marco8, text="Mensaje: *", bg=COLORS["content_bg"], font=("Arial", 12, "bold")).pack(anchor=tk.W, padx=20, pady=(10, 0))
    texto1 = tk.Text(marco8, font=("Arial", 12), width=40, height=6, relief=tk.SOLID, bd=1, wrap=tk.WORD)
    texto1.pack(pady=5, padx=20)
    
    # Buttons (no functionality)
    tk.Button(marco8, text="📧 Enviar Mensaje", bg=COLORS["header_bg"], fg="white", font=("Arial", 12, "bold"), padx=30, pady=10, bd=0).pack(pady=20)
    tk.Button(marco8, text="← Volver al Inicio", bg=COLORS["menu_bg"], fg="black", font=("Arial", 10), padx=15, pady=5, command=show_home).pack(pady=10)

# ========================
# INITIALIZATION
# ========================

# Hamburger menu button
boton_menu = tk.Button(marco1, text="☰", font=("Arial", 24, "bold"), bg=COLORS["header_bg"], fg=COLORS["header_fg"], activebackground=COLORS["accent"], bd=0, command=toggle_menu)
boton_menu.place(x=15, y=15)

# Initialize menu and show home
actualizar_menu()
show_home()

# Start application
ventana.mainloop()
