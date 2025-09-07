# -*- coding: utf-8 -*-
import tkinter as tk
from tkinter import messagebox

# --- Funciones ---
def limpiar_campos():
    tbNombre.delete(0, tk.END)
    tbApellidos.delete(0, tk.END)
    tbEdad.delete(0, tk.END)
    tbEstatura.delete(0, tk.END)
    tbTelefono.delete(0, tk.END)
    var_genero.set(0)

def borrar_fun():
    limpiar_campos()

def guardar_valores():
    # Obtener valores desde los entrys
    nombres = tbNombre.get()
    apellidos = tbApellidos.get()
    edad = tbEdad.get()
    estatura = tbEstatura.get()
    telefono = tbTelefono.get()

    # Obtener el genero de los RadioButtons
    if var_genero.get() == 1:
        genero = "Hombre"
    elif var_genero.get() == 2:
        genero = "Mujer"
    else:
        genero = ""

    # Generar la cadena de caracteres (solo ASCII)
    datos = (
        "Nombres: " + nombres + "\n"
        + "Apellidos: " + apellidos + "\n"
        + "Edad: " + edad + " anios\n"
        + "Estatura: " + estatura + "\n"
        + "Telefonos: " + telefono + "\n"
        + "Genero: " + genero
    )

    # Guardar los datos en el archivo TXT con UTF-8
    with open("302024Datos.txt", "a", encoding="utf-8") as archivo:
        archivo.write(datos + "\n\n")

    # Mostrar mensaje de confirmacion (solo ASCII)
    messagebox.showinfo("Informacion", "Datos guardados con exito:\n\n" + datos)

    # Limpiar los campos
    limpiar_campos()

# --- Ventana ---
ventana = tk.Tk()
ventana.geometry("520x580")
ventana.title("Formulario V0.01")

# Variable para RadioButton
var_genero = tk.IntVar(value=0)

# --- Etiquetas y entradas (solo ASCII en textos) ---
lblNombre = tk.Label(ventana, text="Nombre:")
lblNombre.pack()
tbNombre = tk.Entry(ventana)
tbNombre.pack()

lblApellidos = tk.Label(ventana, text="Apellidos:")
lblApellidos.pack()
tbApellidos = tk.Entry(ventana)
tbApellidos.pack()

lblTelefono = tk.Label(ventana, text="Telefono:")
lblTelefono.pack()
tbTelefono = tk.Entry(ventana)
tbTelefono.pack()

lblEdad = tk.Label(ventana, text="Edad:")
lblEdad.pack()
tbEdad = tk.Entry(ventana)
tbEdad.pack()

lblEstatura = tk.Label(ventana, text="Estatura:")
lblEstatura.pack()
tbEstatura = tk.Entry(ventana)
tbEstatura.pack()

lblGenero = tk.Label(ventana, text="Genero")
lblGenero.pack()

rbHombre = tk.Radiobutton(ventana, text="Hombre", variable=var_genero, value=1)
rbHombre.pack()
rbMujer = tk.Radiobutton(ventana, text="Mujer", variable=var_genero, value=2)
rbMujer.pack()

# --- Botones ---
btnBorrar = tk.Button(ventana, text="Borrar valores", command=borrar_fun)
btnBorrar.pack()

btnGuardar = tk.Button(ventana, text="Guardar", command=guardar_valores)
btnGuardar.pack()

# --- Main loop ---
ventana.mainloop()
