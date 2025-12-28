import math
import tkinter as tk


class Ventana_relatividad:

    def __init__(self):
        self.__ventana = tk.Tk()
        self.__etiquetas = []
        self.__campos = []
        self.__config_ventana()
        self.__agregar_etiquetas()
        self.__agregar_campos()
        self.__agregar_boton()
        self.__ventana.mainloop()

    def __config_ventana(self):
        self.__ventana.geometry("400x300")
        self.__ventana.title("Relatividad")
        self.__ventana.configure(background="#FCFF00")
        self.__ventana.resizable(width=False, height=False)

    def __agregar_etiquetas(self):
        for i in range(0, 6):
            self.__etiquetas.append(tk.Label(self.__ventana, font=("Arial", 12, "bold"), bg="#FCFF00"))

        self.__etiquetas[0].config(text="Ingrese los datos correspondientes:")
        self.__etiquetas[0].place(x=10, y=10)

        self.__etiquetas[1].config(text="- Velocidad [c]")
        self.__etiquetas[1].place(x=30, y=40)

        self.__etiquetas[2].config(text="- Tiempo propio [s]")
        self.__etiquetas[2].place(x=30, y=70)

        self.__etiquetas[3].config(text="- Longitud propia [m]")
        self.__etiquetas[3].place(x=30, y=100)

    def __agregar_campos(self):
        x = 200
        y = 40
        for i in range(0, 3):
            self.__campos.append(tk.Entry(self.__ventana, font=("Arial", 12, "bold"), width=5))
            self.__campos[i].place(x=x, y=y)
            y += 30

    def __agregar_boton(self):
        b1 = tk.Button(self.__ventana, text="CALCULAR", font=("Arial", 12, "bold"), command=self.__calcular)
        b1.place(x=130, y=140)

    def __calcular(self):
        self.__limpiar_errores()
        v = self.__campos[0].get()
        t = self.__campos[1].get()
        l = self.__campos[2].get()
        datos_vacios = v == "" or t == "" or l == ""
        datos_no_numericos = False
        datos_negativos = False
        vel_incorrecta = False
        v_f, t_f, l_f = None, None, None

        try:
            v_f = float(v)
            t_f = float(t)
            l_f = float(l)
            datos_negativos = v_f < 0 or t_f < 0 or l_f < 0
            vel_incorrecta = v_f < 0 or v_f >= 1
        except ValueError:
            datos_no_numericos = True

        hubo_error = datos_vacios or datos_no_numericos or datos_negativos or vel_incorrecta

        if hubo_error:
            self.__mostrar_errores(datos_vacios, datos_no_numericos, datos_negativos, vel_incorrecta)
        else:
            self.__mostrar_resultados(v_f, t_f, l_f)

    def __mostrar_errores(self, datos_vacios, datos_no_numericos, datos_negativos, vel_incorrecta):
        for i in range(0, 3):
            self.__campos[i].config(bg="red")

        msg = None

        if datos_vacios:
            msg = "[ATENCION] Los datos no pueden estar vacios"
        elif datos_no_numericos:
            msg = "[ATENCION] Los datos deben ser numericos"
        elif datos_negativos:
            msg = "[ATENCION] Los datos no deben ser negativos"
        elif vel_incorrecta:
            msg = "[ATENCION] La velocidad debe estar entre 0 y 1"

        self.__etiquetas[4].config(text=msg, fg="red")
        self.__etiquetas[4].place(x=10, y=180)

    def __mostrar_resultados(self, v, t, l):
        dilatacion = Calculos.dilatacion_temporal(v, t)
        contraccion = Calculos.contraccion_longitud(l, v)

        self.__etiquetas[4].config(text=f"Tiempo observado = {dilatacion:.2f} s", fg="black")
        self.__etiquetas[4].place(x=10, y=180)

        self.__etiquetas[5].config(text=f"Longitud contraida = {contraccion:.2f} m")
        self.__etiquetas[5].place(x=10, y=210)

    def __limpiar_errores(self):
        for i in range(0, 3):
            self.__campos[i].config(bg="white")
        for i in range(4, 6):
            self.__etiquetas[i].place_forget()
class Ventana_elem_fisica_molec:

    def __init__(self):
        self.__ventana = tk.Tk()
        self.__etiquetas = []
        self.__campos = []
        self.__config_ventana()
        self.__agregar_etiquetas()
        self.__agregar_campos()
        self.__agregar_botones()
        self.__ventana.mainloop()

    def __agregar_etiquetas(self):
        textos = ["Ingrese los datos correspondientes:", "- Masa atomica del primer elemento [u]",
                  "- Masa atomica del segundo elemento [u]", "- Distancia radial entre ambos atomos [m]",
                  "- Estado rotacional inicial J", "- Estado rotacional final J"]

        for i in range(0, 10):
            self.__etiquetas.append(tk.Label(self.__ventana, font=("Arial", 11, "bold"), bg="#FCFF00"))
        for i in range(0, 6):
            self.__etiquetas[i].config(text=textos[i])

        self.__etiquetas[0].place(x=10, y=10)
        self.__etiquetas[1].place(x=20, y=40)
        self.__etiquetas[2].place(x=20, y=70)
        self.__etiquetas[3].place(x=20, y=100)
        self.__etiquetas[4].place(x=20, y=130)
        self.__etiquetas[5].place(x=20, y=160)

    def __agregar_campos(self):
        for i in range(0, 5):
            self.__campos.append(tk.Entry(self.__ventana, font=("Arial", 11, "bold"), width=5))
        self.__campos[0].place(x=320, y=40)
        self.__campos[1].place(x=320, y=70)
        self.__campos[2].place(x=320, y=100)
        self.__campos[3].place(x=220, y=130)
        self.__campos[4].place(x=220, y=160)

    def __agregar_botones(self):
        b1 = tk.Button(self.__ventana, text="CALCULAR TRANSICION", font=("Arial", 11, "bold"), command=self.calcular)
        b1.place(x=80, y=190)

    def __config_ventana(self):
        self.__ventana.geometry(f"{380}x{320}")
        self.__ventana.resizable(False, False)
        self.__ventana.title("Elementos de la fisica molecular")
        self.__ventana.config(bg="#FCFF00")

    def calcular(self):
        self.__limpiar_errores()
        m1, m2, r, j1, j2 = (campo.get() for campo in self.__campos)
        datos_nulos = any(x == "" for x in (m1, m2, r, j1, j2))
        datos_no_numericos = False

        try:
            m1_f, m2_f, r_f, j1_f, j2_f = map(float, (m1, m2, r, j1, j2))
        except ValueError:
            datos_no_numericos = True
            m1_f = m2_f = r_f = j1_f = j2_f = None

        if not datos_no_numericos:
            datos_negativos = any(x < 0 for x in (m1_f, m2_f, r_f, j1_f, j2_f))
        else:
            datos_negativos = False

        niveles_iguales = (not datos_no_numericos) and j1_f == j2_f
        hay_error = datos_nulos or datos_negativos or niveles_iguales or datos_no_numericos

        if hay_error:
            self.__mostrar_errores(datos_nulos, datos_no_numericos, niveles_iguales, datos_negativos)
        else:
            self.__mostrar_resultados(m1_f, m2_f, r_f, j1_f, j2_f)

    def __mostrar_errores(self, datos_nulos, datos_no_numericos, niveles_iguales, datos_negativos):
        for campo in self.__campos:
            campo.config(bg="red")

        msg = None

        if datos_nulos:
            msg = "[ATENCIÓN] Los datos no pueden estar vacíos"
        elif datos_no_numericos:
            msg = "[ATENCIÓN] Los datos deben ser numéricos"
        elif niveles_iguales:
            msg = "[ATENCIÓN] Los niveles deben ser distintos"
        elif datos_negativos:
            msg = "[ATENCIÓN] Los datos no deben ser negativos"

        self.__etiquetas[9].config(fg="red", text=msg)
        self.__etiquetas[9].place(x=10, y=230)

    def __mostrar_resultados(self, m1_f, m2_f, r_f, j1_f, j2_f):
        masa_reducida = Calculos.masa_reducida(m1_f, m2_f)
        inercia = Calculos.inercia(masa_reducida, r_f)
        dif_ener_rot = Calculos.dif_energia_foton(j1_f, j2_f)

        self.__etiquetas[6].config(text=f"- Masa reducida = {masa_reducida:.2e} Kg")
        self.__etiquetas[6].place(x=10, y=230)

        self.__etiquetas[7].config(text=f"- Momento de inercia = {inercia:.2e} Kg*m^2")
        self.__etiquetas[7].place(x=10, y=260)

        self.__etiquetas[8].config(text=f"- Diferencia de energia rotacional = {dif_ener_rot:.2f} J")
        self.__etiquetas[8].place(x=10, y=290)

    def __limpiar_errores(self):
        for i in range(6, 10):
            self.__etiquetas[i].place_forget()
        for i in range(0, 5):
            self.__campos[i].config(bg="white")

class Ventana_atm_h():

    def __init__(self):
        self.__ventana = tk.Tk()
        self.__etiquetas = []
        self.__campos = []
        self.__config_ventana()
        self.__agregar_etiquetas()
        self.__agregar_campos()
        self.__agregar_botones()
        self.__ventana.mainloop()

    def __config_ventana(self):
        self.__ventana.geometry("580x250")
        self.__ventana.config(bg="#FCFF00")
        self.__ventana.title("El átomo de Hidrogeno")
        self.__ventana.resizable(False, False)

    def __agregar_etiquetas(self):
        for i in range(0, 8):
            self.__etiquetas.append(tk.Label(self.__ventana, font=("Arial", 11, "bold"), bg="#FCFF00"))

        self.__etiquetas[0].config(text="Ingrese los datos correspondientes:")
        self.__etiquetas[0].place(x=10, y=10)

        self.__etiquetas[1].config(text="- Nivel cuantico inicial")
        self.__etiquetas[1].place(x=20, y=40)

        self.__etiquetas[2].config(text="- Nivel cuantico final")
        self.__etiquetas[2].place(x=20, y=70)

        self.__etiquetas[7].config(fg="red")

    def __agregar_campos(self):
        for i in range(0, 2):
            self.__campos.append(tk.Entry(self.__ventana, font=("Arial", 11, "bold"), width=5))

        self.__campos[0].place(x=185, y=40)

        self.__campos[1].place(x=185, y=70)

    def __agregar_botones(self):
        b1 = tk.Button(self.__ventana, text="CALCULAR TRANSICION", command=self.__calcular, font=("Arial", 11, "bold"))
        b1.place(x=30, y=100)

    def __calcular(self):
        self.__limpiar_errores()
        n1 = self.__campos[0].get()
        n2 = self.__campos[1].get()
        valores_nulos = n1 == "" or n2 == ""
        valores_no_numericos = False
        n1_int, n2_int = None, None

        try:
            n1_int, n2_int = int(n1), int(n2)
        except ValueError:
            valores_no_numericos = True

        valores_ceros = n1_int == 0 or n2_int == 0
        valores_iguales = n1_int == n2_int
        valores_negativos = n1_int < 0 or n2_int < 0
        hay_error = valores_iguales or valores_ceros or valores_nulos or valores_no_numericos or valores_negativos
        absorbe = n1_int < n2_int 

        if hay_error:
            self.__mostrar_errores(valores_no_numericos, valores_ceros, valores_nulos, valores_iguales, valores_negativos)
        else:
            self.__mostrar_resultados(n1_int, n2_int, absorbe)

    def __limpiar_errores(self):
        for i in range(3, 8):
            self.__etiquetas[i].place_forget()

        self.__campos[0].config(bg="white")
        self.__campos[1].config(bg="white")

    def __mostrar_errores(self, valores_no_numericos, valores_ceros, valores_nulos, valores_iguales, valores_negativos):
        self.__campos[0].config(bg="red")
        self.__campos[1].config(bg="red")

        msg = None

        if valores_nulos:
            msg = "[ATENCIÓN] Los valores no pueden estar vacíos"
        elif valores_no_numericos:
            msg = "[ATENCIÓN] Los valores de los niveles cuanticos deben ser numeros, no letras"
        elif valores_iguales:
            msg = "[ATENCIÓN] Los valores de los niveles cuanticos deben ser distintos"
        elif valores_ceros:
            msg = "[ATENCIÓN] El valor del numero cuantico no puede ser cero"
        elif valores_negativos:
            msg = "[ATENCIÓN] El valor del numero cuantico no puede ser negativo"

        self.__etiquetas[7].config(text=msg, fg="red")
        self.__etiquetas[7].place(x=10, y=140)

    def __mostrar_resultados(self, n1_int, n2_int, absorbe):
        dif_energia = Calculos.dif_energia_foton(n1_int, n2_int)
        long_onda = Calculos.long_de_onda(dif_energia)
        cant_mov = Calculos.cant_mov_foton(dif_energia)
        frecuencia = Calculos.frec_foton(dif_energia)
        msg = "El atomo de hidrogeno emite radiacion"
        
        if absorbe:
            msg = msg.replace("emite", "absorbe")

        self.__etiquetas[3].config(text=f"- Diferencia de energía = {dif_energia:.2f} J")
        self.__etiquetas[3].place(x=10, y=140)

        self.__etiquetas[4].config(text=f"- Longitud de onda = {long_onda:.2e} nm => {msg}")
        self.__etiquetas[4].place(x=10, y=160)

        self.__etiquetas[5].config(text=f"- Cantidad de movimiento = {cant_mov:.2e} kg·m/s")
        self.__etiquetas[5].place(x=10, y=180)

        self.__etiquetas[6].config(text=f"- Frecuencia = {frecuencia:.2e} Hz")
        self.__etiquetas[6].place(x=10, y=200)
class Calculos:

    c = 3e8
    h = 6.626e-34
    h2 = 1.05457e-34
    u = 1.66e-27

    @classmethod
    def energia_foton(cls, n):
        return -13.66 / n

    @classmethod
    def dif_energia_foton(cls, n1, n2):
        return Calculos.energia_foton(n2) - Calculos.energia_foton(n1)

    @classmethod
    def long_de_onda(cls, e):
        return Calculos.h * Calculos.c / e

    @classmethod
    def frec_foton(cls, e):
        return e / Calculos.h

    @classmethod
    def cant_mov_foton(cls, e):
        long_onda = Calculos.long_de_onda(e)
        return Calculos.h / long_onda

    @classmethod
    def masa_reducida(cls, m1, m2):
        return ((m1 * m2) / (m1 + m2)) * Calculos.u

    @classmethod
    def inercia(cls, mr, r):
        return mr * (r ** 2)

    @classmethod
    def energia_rot_foton(cls, j, inercia):
        return (j * (j + 1) * Calculos.h2) / (8 * (math.pi ** 2) * inercia)

    @classmethod
    def dif_energia_fot_foton(cls, j1, j2, inercia):
        return Calculos.energia_rot_foton(j2, inercia) - Calculos.energia_rot_foton(j1, inercia)

    @classmethod
    def contraccion_longitud(cls, l0, beta):
        gamma = 1 / math.sqrt(1 - beta ** 2)
        return l0 / gamma

    @classmethod
    def dilatacion_temporal(cls, beta, tau):
        gamma = 1 / math.sqrt(1 - beta ** 2)
        return gamma * tau
class Ventana_principal:
    

    def __init__(self):
        self.__ventana = tk.Tk()
        self.__config_ventana()
        self.__agregar_etiquetas()
        self.__agregar_botones()
        self.__ventana.mainloop()

    def __config_ventana(self):
        self.__ventana.geometry(f"{330}x{220}")
        self.__ventana.title("Calculadora")
        self.__ventana.config(bg="#FCFF00")
        self.__ventana.resizable(False, False)

    def __agregar_etiquetas(self):
        l1 = tk.Label(self.__ventana, text="Seleccione un tema:", bg="#FCFF00", font=("Arial", 11, "bold"))
        l1.place(x=10, y=10)

    def __agregar_botones(self):
        textos = ["EL ATOMO DE HIDROGENO", "ELEMENTOS DE LA FISICA MOLECULAR", "RELATIVIDAD", "SALIR"]
        botones = []

        for i in range(0, len(textos)):
            botones.append(tk.Button(self.__ventana, text=textos[i], font=("Arial", 11, "bold")))

        botones[0].config(command=Ventana_atm_h)
        botones[0].place(x=10, y=40)

        botones[1].config(command=Ventana_elem_fisica_molec)
        botones[1].place(x=10, y=80)

        botones[2].config(command=Ventana_relatividad)
        botones[2].place(x=10, y=120)

        def salir():
            self.__ventana.destroy()

        botones[3].config(command=salir)
        botones[3].place(x=130, y=170)

if __name__ == "__main__": Ventana_principal()