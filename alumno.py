import os
os.system('cls')
import tkinter as tk

def panel_alumno():

    ventana = tk.Tk()
    ventana.title("Alumno")
    ventana.geometry("700x500")

    tk.Label(
        ventana,
        text="Panel Alumno",
        font=("Arial",20)
    ).pack(pady=20)

    actividades = tk.Listbox(
        ventana,
        width=40,
        height=10
    )

    actividades.pack()

    datos = [
        "Actividad 1",
        "Actividad 2",
        "Subir evidencia"
    ]

    for dato in datos:
        actividades.insert(tk.END, dato)

    ventana.mainloop()