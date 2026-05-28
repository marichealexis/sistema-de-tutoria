import tkinter as tk
from tutor import panel_tutor
from alumno import panel_alumno


# ---------------- DOCENTE ----------------

def abrir_docente():

    ventana_docente = tk.Toplevel()
    ventana_docente.title("Ingreso Docente")
    ventana_docente.geometry("400x500")
    ventana_docente.config(bg="#0f172a")

    # TITULO
    tk.Label(
        ventana_docente,
        text="Ingreso Docente",
        font=("Arial", 20, "bold"),
        bg="#0f172a",
        fg="white"
    ).pack(pady=20)

    # NOMBRE
    tk.Label(
        ventana_docente,
        text="Nombre Completo",
        bg="#0f172a",
        fg="white",
        font=("Arial", 14)
    ).pack()

    nombre = tk.Entry(
        ventana_docente,
        width=30,
        font=("Arial", 14)
    )

    nombre.pack(pady=10)

    # NUMERO EMPLEADO
    tk.Label(
        ventana_docente,
        text="Número de Empleado",
        bg="#0f172a",
        fg="white",
        font=("Arial", 14)
    ).pack()

    empleado = tk.Entry(
        ventana_docente,
        width=30,
        font=("Arial", 14)
    )

    empleado.pack(pady=10)

    # CONTRASEÑA
    tk.Label(
        ventana_docente,
        text="Contraseña",
        bg="#0f172a",
        fg="white",
        font=("Arial", 14)
    ).pack()

    password = tk.Entry(
        ventana_docente,
        show="*",
        width=30,
        font=("Arial", 14)
    )

    password.pack(pady=10)

    # BOTON ENTRAR
    tk.Button(
        ventana_docente,
        text="Entrar",
        bg="#2563eb",
        fg="white",
        font=("Arial", 14, "bold"),
        width=15,
        command=panel_tutor
    ).pack(pady=20)

    # BOTON SALIR
    tk.Button(
        ventana_docente,
        text="Salir",
        bg="#dc2626",
        fg="white",
        font=("Arial", 12, "bold"),
        width=12,
        command=ventana_docente.destroy
    ).pack(pady=10)


# ---------------- ALUMNO ----------------

def abrir_alumno():

    ventana_alumno = tk.Toplevel()
    ventana_alumno.title("Ingreso Alumno")
    ventana_alumno.geometry("400x500")
    ventana_alumno.config(bg="#0f172a")

    # TITULO
    tk.Label(
        ventana_alumno,
        text="Ingreso Alumno",
        font=("Arial", 20, "bold"),
        bg="#0f172a",
        fg="white"
    ).pack(pady=20)

    # NOMBRE
    tk.Label(
        ventana_alumno,
        text="Nombre Completo",
        bg="#0f172a",
        fg="white",
        font=("Arial", 14)
    ).pack()

    nombre = tk.Entry(
        ventana_alumno,
        width=30,
        font=("Arial", 14)
    )

    nombre.pack(pady=10)

    # NUMERO CONTROL
    tk.Label(
        ventana_alumno,
        text="Número de Control",
        bg="#0f172a",
        fg="white",
        font=("Arial", 14)
    ).pack()

    control = tk.Entry(
        ventana_alumno,
        width=30,
        font=("Arial", 14)
    )

    control.pack(pady=10)

    # CONTRASEÑA
    tk.Label(
        ventana_alumno,
        text="Contraseña",
        bg="#0f172a",
        fg="white",
        font=("Arial", 14)
    ).pack()

    password = tk.Entry(
        ventana_alumno,
        show="*",
        width=30,
        font=("Arial", 14)
    )

    password.pack(pady=10)

    # BOTON ENTRAR
    tk.Button(
        ventana_alumno,
        text="Entrar",
        bg="#16a34a",
        fg="white",
        font=("Arial", 14, "bold"),
        width=15,
        command=panel_alumno
    ).pack(pady=20)

    # BOTON SALIR
    tk.Button(
        ventana_alumno,
        text="Salir",
        bg="#dc2626",
        fg="white",
        font=("Arial", 12, "bold"),
        width=12,
        command=ventana_alumno.destroy
    ).pack(pady=10)


# ---------------- VENTANA PRINCIPAL ----------------

ventana = tk.Tk()
ventana.title("Sistema de Tutorías")
ventana.geometry("500x450")
ventana.config(bg="#0f172a")

# TITULO PRINCIPAL
titulo = tk.Label(
    ventana,
    text="Tecnológico Nacional de México\nInstituto Tecnológico de Pinotepa",
    font=("Arial", 18, "bold"),
    bg="#0f172a",
    fg="white",
    justify="center"
)

titulo.pack(pady=50)

# BOTON DOCENTE
tk.Button(
    ventana,
    text="DOCENTE",
    width=20,
    height=2,
    bg="#2563eb",
    fg="white",
    font=("Arial", 14, "bold"),
    command=abrir_docente
).pack(pady=20)

# BOTON ALUMNO
tk.Button(
    ventana,
    text="ALUMNO",
    width=20,
    height=2,
    bg="#16a34a",
    fg="white",
    font=("Arial", 14, "bold"),
    command=abrir_alumno
).pack(pady=10)

# BOTON SALIR PRINCIPAL
tk.Button(
    ventana,
    text="SALIR",
    width=15,
    bg="#dc2626",
    fg="white",
    font=("Arial", 12, "bold"),
    command=ventana.destroy
).pack(pady=30)

ventana.mainloop()