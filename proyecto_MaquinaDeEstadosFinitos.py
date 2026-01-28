#Proyecto Final Teoría de la Computación
#Maquina de Estados para un Cajero Automático
#Integrantes:
# - Nombre: Abarca Núñez Antonio
# - Nombre: Guzmán Márquez Alan Sabastian 
# - Nombre: Ibarra Bravo Jocelyn Naomi
import tkinter as tk
from tkinter import messagebox

class maquinaEstadosATM:
    def __init__(self):
        # estados
        self.estados = [
            "0: Inicio",                  # 0
            "1: Tarjeta Leída",           # 1
            "2: Validando Clave",         # 2
            "3: Menú Principal",          # 3
            "4: Procesando Retiro",       # 4
            "5: Mostrando Consulta",      # 5
            "6: Procesando Depósito",     # 6
            "7: Finalizando",             # 7
            "8: Error de Clave",          # 8
            "9: Salir"                    # 9
        ]

        # entradas
        self.entradas = [
            "insertar_tarjeta", # 0
            "digitar_clave",    # 1
            "clave_ok",         # 2
            "clave_mal",        # 3
            "retirar",          # 4
            "consultar",        # 5
            "depositar",        # 6
            "continuar",        # 7
            "salir"             # 8
        ]

        # salidas
        self.salidas_texto = [
            "Sistema Listo. Inserte Tarjeta.",      # 0
            "Tarjeta detectada. Ingrese NIP.",      # 1
            "Verificando NIP...",                   # 2
            "Bienvenido. Elija una opción.",        # 3
            "NIP Incorrecto. Intente de nuevo.",    # 4
            "Entregando efectivo. Tome su dinero.", # 5
            "Imprimiendo saldo en pantalla.",       # 6
            "Abriendo ranura de depósito.",         # 7
            "Retire su tarjeta. Gracias.",          # 8
            "Operación cancelada."                  # 9
        ]

        # tabla de transiciones (f)
        # -1 indica transición no válida
        self.matriz_transicion = [
            # Entradas: 0, 1, 2, 3, 4, 5, 6, 7, 8
            [1, -1, -1, -1, -1, -1, -1, -1, -1],  # Est 0 (Inicio) -> Con tarjeta va a 1
            [-1, 2, -1, -1, -1, -1, -1, -1, -1],  # Est 1 (Tarjeta) -> Digita clave va a 2
            [-1, -1, 3, 8, -1, -1, -1, -1, -1],   # Est 2 (Validando) -> OK a 3, MAL a 8
            [-1, -1, -1, -1, 4, 5, 6, -1, 9],     # Est 3 (Menú) -> Selecciona opción
            [-1, -1, -1, -1, -1, -1, -1, 3, -1],  # Est 4 (Retiro) -> Al terminar va a 3
            [-1, -1, -1, -1, -1, -1, -1, 3, -1],  # Est 5 (Consulta) -> Al terminar va a 3
            [-1, -1, -1, -1, -1, -1, -1, 3, -1],  # Est 6 (Depósito) -> Al terminar va a 3
            [-1, -1, -1, -1, -1, -1, -1, -1, 0],  # Est 7 (Finalizado) -> Salir va a 0
            [-1, -1, -1, -1, -1, -1, -1, 0, -1],  # Est 8 (Error Clave) -> Continuar va a 0
            [-1, -1, -1, -1, -1, -1, -1, -1, -1]  # Est 9 (Salir) - Estado final
        ]
        # tabla de funciones de salidas (g)
        self.matriz_salida = [
            # Entradas: 0, 1, 2, 3, 4, 5, 6, 7, 8
            [1, -1, -1, -1, -1, -1, -1, -1, -1],  # 0 -> 1: "Tarjeta detectada..."
            [-1, 2, -1, -1, -1, -1, -1, -1, -1],  # 1 -> 2: "Verificando..."
            [-1, -1, 3, 4, -1, -1, -1, -1, -1],   # 2 -> 3: "Bienvenido" o 4: "NIP Incorrecto"
            [-1, -1, -1, -1, 5, 6, 7, -1, 9],     # 3 -> 5,6,7: Ejecuta acción o 9: Cancela
            [-1, -1, -1, -1, -1, -1, -1, 8, -1],  # 4 -> 8: "Retire su tarjeta"
            [-1, -1, -1, -1, -1, -1, -1, 8, -1],  # 5 -> 8: "Retire su tarjeta"
            [-1, -1, -1, -1, -1, -1, -1, 8, -1],  # 6 -> 8: "Retire su tarjeta"
            [-1, -1, -1, -1, -1, -1, -1, -1, 0],  # 7 -> 0: "Sistema Listo"
            [-1, -1, -1, -1, -1, -1, -1, 0, -1],  # 8 -> 0: "Sistema Listo"
            [-1, -1, -1, -1, -1, -1, -1, -1, -1]  # 9 -> no hay salida
        ]

        # datos para simular (Saldos como enteros para facilitar cálculos)
        self.tarjetasRegistradas = {
            "1234": {"nip": "0000", "saldo": 1000},
            "5678": {"nip": "1111", "saldo": 500},
            "9012": {"nip": "2222", "saldo": 750}
        }

        self.estado_actual = 0
        self.tarjeta_actual = ""

    def transitar(self, entrada): # procesa una entrada y realiza la transición
        i = self.estado_actual
        try:
            j = self.entradas.index(entrada)
        except ValueError:
            return self.estados[i], "Entrada desconocida"

        # 1. obtener siguiente estado de la matriz f
        destino = self.matriz_transicion[i][j]
        
        # 2. obtener salida de la matriz g
        indice_salida = self.matriz_salida[i][j]

        mensaje_salida = ""
        if indice_salida != -1:
            mensaje_salida = self.salidas_texto[indice_salida]

        # transicion efectiva
        if destino != -1:
            self.estado_actual = destino
            return self.estados[self.estado_actual], mensaje_salida
        else:
            return self.estados[self.estado_actual], "Transición no válida"

class CajeroGUI:
    def __init__(self, root, maquina):
        self.maquina = maquina
        self.root = root

        root.title("Cajero Automático - Máquina de Estados")
        root.geometry("500x600")
        root.resizable(True, False)

        tk.Label(root, text="Cajero Automático - Máquina de Estados", font=("Arial", 18, "bold")).pack(pady=10)

        # labels para ver las transiciones
        self.frame_info = tk.Frame(root, relief="groove", borderwidth=2)
        self.frame_info.pack(fill="x", padx=20, pady=10)

        tk.Label(self.frame_info, text="Estado Actual:", font=("Arial", 10)).pack()
        self.lbl_estado = tk.Label(self.frame_info, text=self.maquina.estados[0], font=("Arial", 14, "bold"), fg="darkblue")
        self.lbl_estado.pack(pady=5)

        tk.Label(self.frame_info, text="Salida de la Máquina (Output):", font=("Arial", 10)).pack()
        self.lbl_salida = tk.Label(self.frame_info, text="Sistema Listo.", font=("Courier", 12, "bold"), fg="green")
        self.lbl_salida.pack(pady=5)

        # pantalla del cajero
        self.entry_frame = tk.Frame(root)
        self.entry_frame.pack(pady=10)
        tk.Label(self.entry_frame, text="Pantalla / Teclado:").pack()
        entrada_val = (root.register(self.validarEntradaNumerica), '%P') #validacion de entrada numerica
        self.txtEntrada = tk.Entry(self.entry_frame, font=("Arial", 14), justify="center", validate="key", validatecommand=entrada_val)
        self.txtEntrada.pack()

        #botones de control
        self.btn_frame = tk.Frame(root)
        self.btn_frame.pack(pady=10)

        # creamos referencias a los botones para poder ocultarlos/mostrarlos
        self.btnInsertar = tk.Button(self.btn_frame, text="Insertar Tarjeta", bg="#dddddd", command=self.evento_insertar)
        self.btnClave = tk.Button(self.btn_frame, text="Confirmar NIP", bg="#dddddd", command=self.evento_validar_nip)
        
        self.btnRetiro = tk.Button(self.btn_frame, text="Retirar Efectivo", width=20, command=self.evento_retiro)
        self.btnConsulta = tk.Button(self.btn_frame, text="Consultar Saldo", width=20, command=self.evento_consulta)
        self.btnDeposito = tk.Button(self.btn_frame, text="Depositar", width=20, command=self.evento_deposito)
        
        self.btnContinuar = tk.Button(self.btn_frame, text="Continuar / Aceptar", bg="#aaffaa", width=20, command=lambda: self.procesar_transicion("continuar"))
        self.btnSalir = tk.Button(self.btn_frame, text="Cancelar / Salir", bg="#ffaaaa", width=20, command=self.evento_salir)

        #iniciar interfaz
        self.actualizar_botones()

    def procesar_transicion(self, entrada_maquina):
        # 1. ejecutar la lógica de la máquina
        nuevo_estado, mensaje_salida = self.maquina.transitar(entrada_maquina)

        # 2. actualizar la vista
        self.lbl_estado.config(text=nuevo_estado)
        if mensaje_salida:
            self.lbl_salida.config(text=mensaje_salida)
        
        # 3. limpiar entrada y reordenar botones
        self.txtEntrada.delete(0, tk.END)
        self.actualizar_botones()

    def actualizar_botones(self):
        # actualiza la visibilidad de los botones segun el estado actual
        for btn in self.btn_frame.winfo_children():
            btn.pack_forget()

        estado_idx = self.maquina.estado_actual

        if estado_idx == 0: # inicio
            self.btnInsertar.pack(pady=5)
        elif estado_idx == 1: # tarjeta insertada
            self.btnClave.pack(pady=5)
        elif estado_idx == 3: # menu principal
            self.btnRetiro.pack(pady=2)
            self.btnConsulta.pack(pady=2)
            self.btnDeposito.pack(pady=2)
            self.btnSalir.pack(pady=10)
        elif estado_idx in [4, 5, 6]: # procesando operaciones
            self.btnContinuar.pack(pady=5)
        elif estado_idx == 7: #finalizado
            self.btnSalir.pack(pady=5) #salir para volver al inicio
        elif estado_idx == 8: #error
            self.btnContinuar.pack(pady=5)
    
    def evento_insertar(self):
        tarjeta = self.txtEntrada.get()
        if not tarjeta:
            messagebox.showinfo("Info", "Ingrese un numero de tarjeta")
            return
        if any(tarjeta == t for t in self.maquina.tarjetasRegistradas.keys()):
            self.maquina.tarjeta_actual = tarjeta
            self.procesar_transicion("insertar_tarjeta")
        else:
            messagebox.showerror("Error", "Tarjeta no reconocida")

    def evento_validar_nip(self):
        nip = self.txtEntrada.get()
        if not nip:
            messagebox.showinfo("Info", "Ingrese su NIP")
            return
        
        #primero transitar al estado de validación
        self.procesar_transicion("digitar_clave")
        
        #verificación interna
        correcto = self.maquina.tarjetasRegistradas[self.maquina.tarjeta_actual]["nip"]
        if nip == correcto:
            self.procesar_transicion("clave_ok")
        else:
            messagebox.showerror("Error", "NIP Incorrecto")
            self.procesar_transicion("clave_mal")
            self.evento_salir()  # salir al error de nip

    def evento_retiro(self): #funcion para retirar dinero
        monto = self.txtEntrada.get()
        if not monto:
            messagebox.showinfo("Info", "Ingrese el monto a retirar")
            return
        if int(monto) <= self.maquina.tarjetasRegistradas[self.maquina.tarjeta_actual]["saldo"]:
            saldoAnterior = int(self.maquina.tarjetasRegistradas[self.maquina.tarjeta_actual]["saldo"])
            nuevo_saldo = saldoAnterior - int(monto)
            self.maquina.tarjetasRegistradas[self.maquina.tarjeta_actual]["saldo"] = nuevo_saldo
            self.procesar_transicion("retirar")
            messagebox.showinfo("Banco", f"Retiro exitoso.\nSaldo Nuevo: ${nuevo_saldo}")
        else:
            messagebox.showwarning("Banco", "Fondos insuficientes")
            self.txtEntrada.delete(0, tk.END)
            return

    def evento_consulta(self):  #funcion para consultar saldo
        self.procesar_transicion("consultar")
        messagebox.showinfo("Banco", f"Su saldo es: ${self.maquina.tarjetasRegistradas[self.maquina.tarjeta_actual]['saldo']}")
        self.txtEntrada.delete(0, tk.END)

    def evento_deposito(self):  #funcion para depositar dinero
        monto = self.txtEntrada.get()
        if not monto:
            messagebox.showinfo("Info", "Ingrese el monto a depositar")
            return
        monto = int(monto)
        saldoAnterior = int(self.maquina.tarjetasRegistradas[self.maquina.tarjeta_actual]["saldo"])
        nuevo_saldo = saldoAnterior + monto
        self.maquina.tarjetasRegistradas[self.maquina.tarjeta_actual]["saldo"] = nuevo_saldo
        self.procesar_transicion("depositar")
        messagebox.showinfo("Banco", f"Depósito aceptado.\nSaldo Nuevo: ${nuevo_saldo}")

    def evento_salir(self):  #funcion para salir o cancelar
        self.procesar_transicion("salir")
        self.maquina.estado_actual = 0
        self.maquina.tarjeta_actual = ""
        self.txtEntrada.delete(0, tk.END)
        self.lbl_salida.config(text="Sistema Listo. Inserte Tarjeta.")
        for btn in self.btn_frame.winfo_children():
            btn.pack_forget()
        self.actualizar_botones()



    def validarEntradaNumerica(self, entrada): #funcion para que los entry solo acepten numeros
        if entrada == "":
            return True
        return entrada.isdigit()

if __name__ == "__main__":
    root = tk.Tk()
    maquina = maquinaEstadosATM()
    app = CajeroGUI(root, maquina)
    root.mainloop()