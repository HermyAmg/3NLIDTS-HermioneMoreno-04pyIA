# Formulario de registro mejorado - Version compatible Windows
import tkinter as tk
from tkinter import messagebox
import re
import os
from datetime import datetime

# Variables globales
ventana = None
tb_nombre = None
tb_apellidos = None
tb_edad = None
tb_estatura = None
tb_telefono = None
tb_email = None
var_genero = None

def limpiar_campos():
    """Limpia todos los campos del formulario"""
    tb_nombre.delete(0, tk.END)
    tb_apellidos.delete(0, tk.END)
    tb_edad.delete(0, tk.END)
    tb_estatura.delete(0, tk.END)
    tb_telefono.delete(0, tk.END)
    tb_email.delete(0, tk.END)
    var_genero.set(0)

def validar_solo_letras(texto):
    """Valida que el texto contenga solo letras"""
    return re.match(r'^[a-zA-Z\s]+$', texto) is not None

def validar_email(email):
    """Valida formato de email"""
    if not email:  # Email es opcional
        return True
    return re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email) is not None

def validar_telefono(telefono):
    """Valida formato de telefono"""
    return re.match(r'^[\d\-\+\(\)\s]{8,15}$', telefono) is not None

def validar_campos():
    """Valida todos los campos y retorna lista de errores"""
    errores = []
    
    # Obtener valores
    nombres = tb_nombre.get().strip()
    apellidos = tb_apellidos.get().strip()
    edad = tb_edad.get().strip()
    estatura = tb_estatura.get().strip()
    telefono = tb_telefono.get().strip()
    email = tb_email.get().strip()
    
    # Validar nombres
    if not nombres:
        errores.append("- El campo Nombres es obligatorio")
    elif len(nombres) < 2:
        errores.append("- El nombre debe tener al menos 2 caracteres")
    elif not validar_solo_letras(nombres):
        errores.append("- El nombre solo debe contener letras")
    
    # Validar apellidos
    if not apellidos:
        errores.append("- El campo Apellidos es obligatorio")
    elif len(apellidos) < 2:
        errores.append("- Los apellidos deben tener al menos 2 caracteres")
    elif not validar_solo_letras(apellidos):
        errores.append("- Los apellidos solo deben contener letras")
    
    # Validar edad
    if not edad:
        errores.append("- El campo Edad es obligatorio")
    else:
        try:
            edad_num = int(edad)
            if edad_num < 0 or edad_num > 120:
                errores.append("- La edad debe estar entre 0 y 120 anos")
        except ValueError:
            errores.append("- La edad debe ser un numero valido")
    
    # Validar estatura
    if not estatura:
        errores.append("- El campo Estatura es obligatorio")
    else:
        try:
            estatura_num = float(estatura)
            if estatura_num < 0.5 or estatura_num > 3.0:
                errores.append("- La estatura debe estar entre 0.5 y 3.0 metros")
        except ValueError:
            errores.append("- La estatura debe ser un numero valido")
    
    # Validar telefono
    if not telefono:
        errores.append("- El campo Telefono es obligatorio")
    elif not validar_telefono(telefono):
        errores.append("- El telefono debe tener entre 8 y 15 caracteres")
    
    # Validar email
    if not validar_email(email):
        errores.append("- El formato del email no es valido")
    
    # Validar genero
    if var_genero.get() == 0:
        errores.append("- Debe seleccionar un genero")
    
    return errores

def obtener_numero_registro():
    """Obtiene el numero del siguiente registro"""
    try:
        if os.path.exists("datos_formulario.txt"):
            archivo = open("datos_formulario.txt", "r")
            contenido = archivo.read()
            archivo.close()
            return contenido.count("REGISTRO #") + 1
        else:
            return 1
    except:
        return 1

def guardar_valores():
    """Guarda los valores del formulario despues de validarlos"""
    # Validar campos
    errores = validar_campos()
    
    if errores:
        mensaje_error = "Errores encontrados:\n\n" + "\n".join(errores)
        messagebox.showerror("Error de validacion", mensaje_error)
        return
    
    # Obtener valores
    nombres = tb_nombre.get().strip().title()
    apellidos = tb_apellidos.get().strip().title()
    edad = tb_edad.get().strip()
    estatura = tb_estatura.get().strip()
    telefono = tb_telefono.get().strip()
    email = tb_email.get().strip().lower()
    
    # Obtener genero
    genero = ""
    if var_genero.get() == 1:
        genero = "Masculino"
    elif var_genero.get() == 2:
        genero = "Femenino"
    elif var_genero.get() == 3:
        genero = "Otro"
    
    # Generar fecha y hora actual
    fecha_hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    numero_registro = obtener_numero_registro()
    
    # Crear cadena de datos SIN caracteres especiales
    datos = "REGISTRO #" + str(numero_registro) + "\n"
    datos += "Fecha: " + fecha_hora + "\n"
    datos += "Nombres: " + nombres + "\n"
    datos += "Apellidos: " + apellidos + "\n"
    datos += "Edad: " + edad + " anos\n"
    datos += "Estatura: " + estatura + " metros\n"
    datos += "Telefono: " + telefono + "\n"
    datos += "Email: " + (email if email else "No proporcionado") + "\n"
    datos += "Genero: " + genero + "\n"
    datos += "-" * 50 + "\n\n"
    
    try:
        # Guardar usando el metodo mas basico posible
        archivo = open("datos_formulario.txt", "a")
        archivo.write(datos)
        archivo.close()
        
        # Mensaje de confirmacion
        mensaje_exito = "Datos guardados correctamente!\n\n"
        mensaje_exito += "Registro #" + str(numero_registro) + "\n"
        mensaje_exito += "Nombres: " + nombres + "\n"
        mensaje_exito += "Apellidos: " + apellidos + "\n"
        mensaje_exito += "Edad: " + edad + " anos"
        
        messagebox.showinfo("Exito", mensaje_exito)
        
        # Limpiar campos
        limpiar_campos()
        
    except Exception as e:
        messagebox.showerror("Error", "No se pudo guardar: " + str(e))

def ver_datos():
    """Muestra los datos guardados en una nueva ventana"""
    try:
        if not os.path.exists("datos_formulario.txt"):
            messagebox.showinfo("Info", "No hay datos guardados.")
            return
        
        # Crear ventana
        ventana_datos = tk.Toplevel(ventana)
        ventana_datos.title("Datos Guardados")
        ventana_datos.geometry("700x500")
        
        # Crear text widget con scrollbar
        frame = tk.Frame(ventana_datos)
        frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        scrollbar = tk.Scrollbar(frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        texto = tk.Text(frame, yscrollcommand=scrollbar.set, font=("Courier", 9))
        texto.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        scrollbar.config(command=texto.yview)
        
        # Leer archivo
        archivo = open("datos_formulario.txt", "r")
        contenido = archivo.read()
        archivo.close()
        
        texto.insert(tk.END, contenido)
        texto.config(state=tk.DISABLED)
        
    except Exception as e:
        messagebox.showerror("Error", "No se pudieron cargar los datos: " + str(e))

def validar_solo_numeros(event):
    """Valida que solo se ingresen numeros"""
    widget = event.widget
    texto = widget.get()
    if texto and not texto.isdigit():
        widget.delete(len(texto)-1, tk.END)

def validar_solo_decimales(event):
    """Valida que solo se ingresen numeros decimales"""
    widget = event.widget
    texto = widget.get()
    if texto and not re.match(r'^\d*\.?\d*$', texto):
        widget.delete(len(texto)-1, tk.END)

# Crear ventana principal
ventana = tk.Tk()
ventana.geometry("500x600")
ventana.title("Formulario de Registro Mejorado")
ventana.resizable(False, False)

# Variable para genero
var_genero = tk.IntVar()

# Titulo
titulo = tk.Label(ventana, text="FORMULARIO DE REGISTRO", 
                 font=("Arial", 16, "bold"), fg="navy")
titulo.pack(pady=20)

# Frame principal
frame_main = tk.Frame(ventana)
frame_main.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)

# Nombres
tk.Label(frame_main, text="Nombres:*", font=("Arial", 10, "bold")).pack(anchor="w")
tb_nombre = tk.Entry(frame_main, font=("Arial", 10), width=40)
tb_nombre.pack(pady=(0, 10), fill=tk.X)

# Apellidos
tk.Label(frame_main, text="Apellidos:*", font=("Arial", 10, "bold")).pack(anchor="w")
tb_apellidos = tk.Entry(frame_main, font=("Arial", 10), width=40)
tb_apellidos.pack(pady=(0, 10), fill=tk.X)

# Edad
tk.Label(frame_main, text="Edad:*", font=("Arial", 10, "bold")).pack(anchor="w")
tb_edad = tk.Entry(frame_main, font=("Arial", 10), width=40)
tb_edad.pack(pady=(0, 10), fill=tk.X)
tb_edad.bind('<KeyRelease>', validar_solo_numeros)

# Estatura
tk.Label(frame_main, text="Estatura (metros):*", font=("Arial", 10, "bold")).pack(anchor="w")
tb_estatura = tk.Entry(frame_main, font=("Arial", 10), width=40)
tb_estatura.pack(pady=(0, 10), fill=tk.X)
tb_estatura.bind('<KeyRelease>', validar_solo_decimales)

# Telefono
tk.Label(frame_main, text="Telefono:*", font=("Arial", 10, "bold")).pack(anchor="w")
tb_telefono = tk.Entry(frame_main, font=("Arial", 10), width=40)
tb_telefono.pack(pady=(0, 10), fill=tk.X)

# Email
tk.Label(frame_main, text="Email:", font=("Arial", 10, "bold")).pack(anchor="w")
tb_email = tk.Entry(frame_main, font=("Arial", 10), width=40)
tb_email.pack(pady=(0, 10), fill=tk.X)

# Genero
tk.Label(frame_main, text="Genero:*", font=("Arial", 10, "bold")).pack(anchor="w", pady=(10, 5))
frame_genero = tk.Frame(frame_main)
frame_genero.pack(fill=tk.X, pady=(0, 15))

tk.Radiobutton(frame_genero, text="Masculino", variable=var_genero, value=1).pack(side=tk.LEFT, padx=10)
tk.Radiobutton(frame_genero, text="Femenino", variable=var_genero, value=2).pack(side=tk.LEFT, padx=10)
tk.Radiobutton(frame_genero, text="Otro", variable=var_genero, value=3).pack(side=tk.LEFT, padx=10)

# Nota
tk.Label(frame_main, text="* Campos obligatorios", font=("Arial", 8), fg="red").pack(pady=5)

# Botones
frame_botones = tk.Frame(frame_main)
frame_botones.pack(fill=tk.X, pady=20)

btn_limpiar = tk.Button(frame_botones, text="Limpiar", command=limpiar_campos, 
                       font=("Arial", 10), width=12)
btn_limpiar.pack(side=tk.LEFT, padx=5)

btn_guardar = tk.Button(frame_botones, text="Guardar", command=guardar_valores, 
                       font=("Arial", 10, "bold"), width=12, bg="lightgreen")
btn_guardar.pack(side=tk.LEFT, padx=5)

btn_ver = tk.Button(frame_botones, text="Ver Datos", command=ver_datos, 
                   font=("Arial", 10), width=12, bg="lightblue")
btn_ver.pack(side=tk.LEFT, padx=5)

# Ejecutar aplicacion
ventana.mainloop()
