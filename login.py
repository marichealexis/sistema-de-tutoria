import os
os.system('cls')

import tkinter as tk
from tutor import panel_tutor
from alumno import panel_alumno

def entrar():

    correo = correo_entry.get()

    if "tutor" in correo:
        ventana.destroy()
        panel_tutor()

    else:
        ventana.destroy()
        panel_alumno()


ventana = tk.Tk()
ventana.title("Sistema de Tutorías")
ventana.geometry("600x500")
ventana.config(bg="#0f172a")

# TÍTULO
titulo = tk.Label(
    ventana,
    text="Tecnológico Nacional de México\nInstituto Tecnológico de Pinotepa",
    font=("Arial", 28, "bold"),
    bg="#0f172a",
    fg="white"
)

titulo.pack(pady=40)

# FRAME CENTRAL
frame = tk.Frame(
    ventana,
    bg="#1e293b",
    width=400,
    height=300
)

frame.pack()

# CORREO
label_correo = tk.Label(
    frame,
    text="Correo",
    font=("Arial", 14),
    bg="#1e293b",
    fg="white"
)

label_correo.place(x=40, y=40)

correo_entry = tk.Entry(
    frame,
    width=28,
    font=("Arial", 14),
    bg="#334155",
    fg="white",
    insertbackground="white"
)

correo_entry.place(x=40, y=75)

# CONTRASEÑA
label_password = tk.Label(
    frame,
    text="Contraseña",
    font=("Arial", 14),
    bg="#1e293b",
    fg="white"
)

label_password.place(x=40, y=130)

password = tk.Entry(
    frame,
    show="*",
    width=28,
    font=("Arial", 14),
    bg="#334155",
    fg="white",
    insertbackground="white"
)

password.place(x=40, y=165)

# BOTÓN
boton = tk.Button(
    frame,
    text="Iniciar Sesión",
    command=entrar,
    font=("Arial", 14, "bold"),
    bg="#2563eb",
    fg="white",
    activebackground="#1d4ed8",
    activeforeground="white",
    width=20,
    cursor="hand2"
)

boton.place(x=75, y=230)

def login():
    ventana.mainloop()