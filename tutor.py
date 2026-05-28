import os
os.system('cls')

import tkinter as tk

def panel_tutor():

    ventana = tk.Tk()
    ventana.title("Panel Tutor")
    ventana.geometry("900x500")
    ventana.config(bg="#f0f4f7")

    titulo = tk.Label(
        ventana,
        text="Panel del Tutor",
        font=("Arial", 24, "bold"),
        bg="#f0f4f7",
        fg="#003366"
    )

    titulo.pack(pady=20)

    frame = tk.Frame(
        ventana,
        bg="white",
        bd=2,
        relief="solid"
    )

    frame.pack(fill="both", expand=True, padx=20, pady=10)

    tk.Label(
        frame,
        text="Tutorados",
        font=("Arial", 16, "bold"),
        bg="white"
    ).place(x=20, y=20)

    lista = tk.Listbox(
        frame,
        width=30,
        height=15,
        font=("Arial", 12)
    )

    lista.place(x=20, y=60)

    alumnos = [
        "Juan Pérez",
        "María López",
        "Carlos García",
        "Ana Torres"
    ]

    for alumno in alumnos:
        lista.insert(tk.END, alumno)

    tk.Label(
        frame,
        text="Nueva Actividad",
        font=("Arial", 16, "bold"),
        bg="white"
    ).place(x=350, y=20)

    tk.Label(
        frame,
        text="Título",
        bg="white"
    ).place(x=350, y=70)

    titulo_act = tk.Entry(frame, width=40)
    titulo_act.place(x=420, y=70)

    tk.Label(
        frame,
        text="Descripción",
        bg="white"
    ).place(x=350, y=110)

    descripcion = tk.Text(
        frame,
        width=40,
        height=5
    )

    descripcion.place(x=420, y=110)

    boton = tk.Button(
        frame,
        text="Publicar Actividad",
        bg="#007acc",
        fg="white",
        font=("Arial", 12, "bold")
    )

    boton.place(x=470, y=250)

    ventana.mainloop()