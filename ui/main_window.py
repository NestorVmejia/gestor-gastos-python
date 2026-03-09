import customtkinter as ctk
import matplotlib.pyplot as plt


from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from openpyxl import Workbook
from openpyxl.styles import Font
from tkinter import filedialog

from services import obtener_ingresos
from services import eliminar_ingresos
from services import agregar_ingresos
from services import agregar_gasto
from services import obtener_gastos
from services import eliminar_gasto
from tkinter import messagebox

class MainWindow (ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Gestor de Gastos")
        self.geometry("900x600")
        
        self.build_ui()
        
    def build_ui(self):
        self.tabview = ctk.CTkTabview(self)
        self.tabview.pack(fill="both", expand = True, padx = 20, pady = 20)

        self.tab_gastos = self.tabview.add("Gastos")
        self.tab_ingresos = self.tabview.add("Ingresos")
        self.tab_reportes = self.tabview.add("Reportes")
        
        self.build_gastos_tab()
        self.build_ingresos_tab()
        self.build_reportes_tab()
        
    def build_ingresos_tab(self):
        self.label_title_ingresos = ctk.CTkLabel(
            self.tab_ingresos, 
            text="Gestor de ingresos", 
            font=("Arial", 24, "bold")
        )   
        self.label_title_ingresos.pack(pady=20)
        
        self.button_add_ingreso =ctk.CTkButton(
            self.tab_ingresos,
            text="Añadir ingreso",
            command=self.mostrar_formulario_ingreso,
            width=200,
            height=40
        )
        self.button_add_ingreso.pack(pady=10)
        # Headers
        self.frame_headers_ingresos = ctk.CTkFrame(self.tab_ingresos)
        self.frame_headers_ingresos.pack(fill="x", padx=20)

        headers = ["DESCRIPCIÓN", "MONTO", "CATEGORÍA", "ACCIÓN"]

        self.frame_headers_ingresos.grid_columnconfigure(0, weight=3)
        self.frame_headers_ingresos.grid_columnconfigure(1, weight=1)
        self.frame_headers_ingresos.grid_columnconfigure(2, weight=2)
        self.frame_headers_ingresos.grid_columnconfigure(3, weight=1)

        for i, header in enumerate(headers):
            ctk.CTkLabel(
                self.frame_headers_ingresos,
                text=header,
                font=("Arial", 14, "bold")
            ).grid(row=0, column=i, sticky="ew", padx=5)

        self.frame_lista_ingresos = ctk.CTkFrame(self.tab_ingresos)
        self.frame_lista_ingresos.pack(fill="both", expand=True, padx=20, pady=10)

        self.label_total_ingresos = ctk.CTkLabel(
            self.tab_ingresos,
            text="Total: $0.00",
            font=("Arial", 18, "bold")
        )
        self.label_total_ingresos.pack(pady=10)

        self.mostrar_ingresos()
        
    def build_gastos_tab(self):
        # ====== TITULO =======
        self.label_title = ctk.CTkLabel(
            self.tab_gastos,
            text =" Gestor de gastos",
            font =("Arial", 24, "bold")
        )
        self.label_title.pack(pady=20)
        #========Boton agregar =====
        self.button_add = ctk.CTkButton(
            self.tab_gastos,
            text="Agregar Gastos",
            command=self.mostrar_formulario,
            width=200,
            height=40
        )
        self.button_add.pack(pady=10)
        # ===== ENCABEZADOS =====
        self.frame_headers = ctk.CTkFrame(self.tab_gastos)
        self.frame_headers.pack(fill="x", padx=20)

        headers = ["DESCRIPCIÓN", "MONTO", "CATEGORÍA", "ACCIÓN"]

        self.frame_headers.grid_columnconfigure(0, weight=3)
        self.frame_headers.grid_columnconfigure(1, weight=1)
        self.frame_headers.grid_columnconfigure(2, weight=2)
        self.frame_headers.grid_columnconfigure(3, weight=1)

        for i, header in enumerate(headers):
            ctk.CTkLabel(
                self.frame_headers,
                text=header,
                font=("Arial", 14, "bold")
            ).grid(row=0, column=i, sticky="ew", padx=5)

        # ===== LISTA =====
        self.frame_lista = ctk.CTkFrame(self.tab_gastos)
        self.frame_lista.pack(fill="both", expand=True, padx=20, pady=10)

        # ===== TOTAL =====
        self.label_total = ctk.CTkLabel(
            self.tab_gastos,
            text="Total: $0.00",
            font=("Arial", 18, "bold")
        )
        self.label_total.pack(pady=10)

        self.mostrar_gastos()
        
    def mostrar_formulario(self):
        self.top =ctk.CTkToplevel(self)
        self.top.title("Nuevo Gasto")
        self.top.geometry("400x300")
        
        ctk.CTkLabel(self.top, text ="descripción").pack(pady=5)
        self.entry_description = ctk.CTkEntry(self.top)
        self.entry_description.pack(pady=5)
        
        ctk.CTkLabel(self.top, text ="monto").pack(pady=5)
        self.entry_monto = ctk.CTkEntry(self.top)
        self.entry_monto.pack(pady=5)
        
        ctk.CTkLabel(self.top, text ="categoria").pack(pady=5)
        self.entry_Categoria = ctk.CTkEntry(self.top)
        self.entry_Categoria.pack(pady=5)
        
        ctk.CTkButton(
            self.top,
            text= "Guardar",
            command=self.guardar_gasto
        ).pack(pady=5)
        
    def guardar_gasto(self):
        descripcion = self.entry_description.get()
        monto = self.entry_monto.get()
        categoria = self.entry_Categoria.get()
        
        if not descripcion or not monto or not categoria:
            messagebox.showerror("ERROR: ", "Todos los campos son oobligatorios")
            return
        try:
            monto = float(monto)
            
        except ValueError:
            messagebox.showerror("ERROR; ", "El monto debe ser un número válido")
            return
        
        agregar_gasto(descripcion, monto, categoria)
            
        messagebox.showinfo("ÉXITO: ", " El gasto se registro correctamente")
        
        self.mostrar_gastos()
        self.actualizar_dashboard()
        self.top.destroy()
        
    def mostrar_gastos(self):
        # Limpiar frame 
        for widget in self.frame_lista.winfo_children():
            widget.destroy()    
            
        gastos = obtener_gastos()
        total = 0
        
        for gasto in gastos:
            id_, descripcion, monto, categoria, fecha = gasto
            total += monto
            
            fila=ctk.CTkFrame(self.frame_lista)
            fila.pack(fill="x", pady=2)
            
            fila.grid_columnconfigure(0, weight=3)
            fila.grid_columnconfigure(1, weight=1)
            fila.grid_columnconfigure(2, weight=2)
            fila.grid_columnconfigure(3, weight=1)

                
            ctk.CTkLabel(
                fila,
                text=descripcion,
                anchor="w"
            ).grid(row=0, column=0, sticky ="ew", padx=5)
            
            ctk.CTkLabel(
                fila,
                text=f" $ {monto:.2f}",
                anchor="center"
            ).grid(row=0, column=1, sticky ="ew", padx=5)
            
            ctk.CTkLabel(
                fila,
                text=categoria,
            ).grid(row=0, column=2, sticky ="ew", padx=5)

            ctk.CTkButton(
                fila,
                text="Eliminar",
                width=80,
                command=lambda id_=id_: self.eliminar_gasto_ui(id_)
            ).grid(row=0, column=3, sticky ="ew", padx=5)  
                    
        self.label_total.configure(text=f"Total: ${total:.2f}")
        
    def eliminar_gasto_ui(self, gasto_id):
        confirmacion= messagebox.askyesno(
            "Confirmar eliminación", 
            "¿Estás seguro de que deseas eliminar este gasto?"
        )
        if confirmacion:
            eliminar_gasto(gasto_id)
            self.actualizar_dashboard()
            self.mostrar_gastos()
    
    def mostrar_ingresos(self):
        
        for widget in self.frame_lista_ingresos.winfo_children():
            widget.destroy()
        ingresos = obtener_ingresos()
        total= 0
        
        for ingreso in ingresos:
            id_, descripcion, monto, categoria, fecha = ingreso
            total +=monto
            
            
            fila = ctk.CTkFrame(self.frame_lista_ingresos)
            fila.pack(fill="x", pady=2)
            
            fila.grid_columnconfigure(0, weight=3)
            fila.grid_columnconfigure(1, weight=1)
            fila.grid_columnconfigure(2, weight=2)
            fila.grid_columnconfigure(3, weight=1)
            
            ctk.CTkLabel(
                fila,
                text=descripcion
            ).grid(row=0, column=0, sticky="ew", padx=5)
            
            ctk.CTkLabel(
            fila,
            text=f"$ {monto:.2f}"
            ).grid(row=0, column=1, sticky="ew", padx=5)

            ctk.CTkLabel(
            fila,
            text=categoria
            ).grid(row=0, column=2, sticky="ew", padx=5)

            ctk.CTkButton(
            fila,
            text="Eliminar",
            width=80,
            command=lambda id_=id_: self.eliminar_ingreso_ui(id_)
            ).grid(row=0, column=3, padx=5)

        self.label_total_ingresos.configure(text=f"Total: ${total:.2f}")
        
    def eliminar_ingreso_ui(self, ingreso_id):
        confirmacion=messagebox.askyesno(
            "confirmar eliminación", 
            "Quieres eliminar este ingreso?"
        )
        if confirmacion:
            eliminar_ingresos(ingreso_id)
            self.actualizar_dashboard()
            self.mostrar_ingresos()
            
    def mostrar_formulario_ingreso(self):

        self.top_ingreso = ctk.CTkToplevel(self)
        self.top_ingreso.title("Nuevo Ingreso")
        self.top_ingreso.geometry("400x300")

        ctk.CTkLabel(self.top_ingreso, text="Descripción").pack(pady=5)
        self.entry_desc_ingreso = ctk.CTkEntry(self.top_ingreso)
        self.entry_desc_ingreso.pack(pady=5)

        ctk.CTkLabel(self.top_ingreso, text="Monto").pack(pady=5)
        self.entry_monto_ingreso = ctk.CTkEntry(self.top_ingreso)
        self.entry_monto_ingreso.pack(pady=5)

        ctk.CTkLabel(self.top_ingreso, text="Categoría").pack(pady=5)
        self.entry_categoria_ingreso = ctk.CTkEntry(self.top_ingreso)
        self.entry_categoria_ingreso.pack(pady=5)

        ctk.CTkButton(
            self.top_ingreso,
            text="Guardar",
            command=self.guardar_ingreso
        ).pack(pady=10)
        
    def guardar_ingreso(self):

        descripcion = self.entry_desc_ingreso.get()
        monto = self.entry_monto_ingreso.get()
        categoria = self.entry_categoria_ingreso.get()

        if not descripcion or not monto or not categoria:
            messagebox.showerror("Error", "Todos los campos son obligatorios")
            return

        try:
            monto = float(monto)
        except ValueError:
            messagebox.showerror("Error", "El monto debe ser numérico")
            return
        
        agregar_ingresos(descripcion, monto, categoria)

        messagebox.showinfo("Éxito", "Ingreso registrado correctamente")

        self.mostrar_ingresos()
        self.actualizar_dashboard()
        self.top_ingreso.destroy()
    
    def build_reportes_tab(self):
        
        self.label_dashboard = ctk.CTkLabel(
            self.tab_reportes,
            text="Dashboard financiero",
            font= ("Arial", 24, "bold")
        )
        self.label_dashboard.pack(pady=20)
        #filtro por mes
        self.label_filtro =ctk.CTkLabel(
            self.tab_reportes,
            text=" Filtrar por mes: "
        )
        self.label_filtro.pack()
        
        self.combo_mes = ctk.CTkOptionMenu(
            self.tab_reportes,
            values=[
                "TODOS",
                "01","02","03","04","05","06",
                "07","08","09","10","11","12"
            ],
            command=self.cambiar_mes
        )
        self.combo_mes.pack(pady=5)
        self.combo_mes.set("Todos")
        
        #contenedor de metrcias
        
        self.frame_metricas = ctk.CTkFrame(self.tab_reportes)
        self.frame_metricas.pack(fill="x", padx=20, pady=10)
        
        self.frame_metricas.grid_columnconfigure(0, weight=1)
        self.frame_metricas.grid_columnconfigure(1, weight=1)
        self.frame_metricas.grid_columnconfigure(2, weight=1)
        
        # ======= CARD INGRESOS =======
        self.card_ingresos =ctk.CTkFrame(self.frame_metricas, corner_radius=10)
        self.card_ingresos.grid(row=0, column=0, padx=10, pady=10, sticky="ew")
        
        ctk.CTkLabel(
            self.card_ingresos,
            text="Ingresos",
            font=("Arial", 16)
        ).pack(pady=(10,5))
        
        self.label_total_ing = ctk.CTkLabel(
            self.card_ingresos,
            text="$0.00",
            font=("Arial", 24,"bold")
        )
        self.label_total_ing.pack(pady=(0,10))
        
        # ======= CARD GASTOS =======
        self.card_gastos =ctk.CTkFrame(self.frame_metricas, corner_radius=10)
        self.card_gastos.grid(row=0, column=1, padx=10, pady=10, sticky="ew")
        
        ctk.CTkLabel(
            self.card_gastos,
            text="Gastos",
            font=("Arial", 16)
        ).pack(pady=(10,5))
        
        self.label_total_gas = ctk.CTkLabel(
            self.card_gastos,
            text="$0.00",
            font=("Arial", 24,"bold")
        )
        self.label_total_gas.pack(pady=(0,10))
        
        # ======= CARD BALANCE =======
        self.card_balance =ctk.CTkFrame(self.frame_metricas, corner_radius=10)
        self.card_balance.grid(row=0, column=2, padx=10, pady=10, sticky="ew")
        
        ctk.CTkLabel(
            self.card_balance,
            text="Balance",
            font=("Arial", 16)
        ).pack(pady=(10,5))
        
        self.label_balance = ctk.CTkLabel(
            self.card_balance,
            text="$0.00",
            font=("Arial", 24,"bold")
        )
        self.label_balance.pack(pady=(0,10))
        
        #barra de progreso de gastos
        self.progresos_label =ctk.CTkLabel(self.tab_reportes, text=" Uso de ingresos: 0%")
        self.progresos_label.pack(pady=5)
        
        self.progress_bar =ctk.CTkProgressBar(self.tab_reportes, width=400)
        self.progress_bar.pack(pady=5)
        self.progress_bar.set(0)
        
        #boton de exportar
        self.button_exportar= ctk.CTkButton(
            self.tab_reportes,
            text="Exportar a excel",
            command=self.exportar_excel,
            width=200,
            height=40
        )
        self.button_exportar.pack(pady=10)
        
        # Frame gráfico
        self.frame_grafica = ctk.CTkFrame(self.tab_reportes)
        self.frame_grafica.pack(fill="both", expand=True, padx=20, pady=20)

        self.actualizar_dashboard()
    def cambiar_mes(self, valor):
        self.actualizar_dashboard()    
        
    def actualizar_dashboard(self):
    # Limpiar gráfica anterior
        for widget in self.frame_grafica.winfo_children():
            widget.destroy()

        ingresos = obtener_ingresos()
        gastos = obtener_gastos()
        
        mes_seleccionado= self.combo_mes.get()
        if mes_seleccionado != "TODOS":
            ingresos=[
                i  for i in ingresos
                if i[4].split("-")[1] == mes_seleccionado
            ]
            gastos =[
                g for g in gastos
                if g[4].split("-")[1]== mes_seleccionado
            ]
        total_ingresos = sum(float(i[2]) for i in ingresos)
        total_gastos = sum(float(g[2]) for g in gastos)
        balance = total_ingresos - total_gastos

        self.label_total_ing.configure(text=f"Ingresos: ${total_ingresos:.2f}")
        self.label_total_gas.configure(text=f"Gastos: ${total_gastos:.2f}")
        # BALANCE CON COLOR DINAMICO
        self.label_balance.configure(text=f"Balance: ${balance:.2f}")
        if balance>0:
            self.label_balance.configure(text_color="green")
        elif balance < 0:
            self.label_balance.configure(text_color="red")
        else:
            self.label_balance.configure(text_color="gray")
        
        if total_ingresos >0:
            porcentaje = total_gastos/ total_ingresos
        else:
            porcentaje = 0
            
        self.progress_bar.set(porcentaje)
        self.progresos_label.configure(text=f"Uso de ingresos: {porcentaje*100:.1f}%")
            
        # ===== AGRUPAR INGRESOS =====
        categorias_ing = {}
        for ingreso in ingresos:
            categoria = ingreso[3]
            monto = float(ingreso[2])
            categorias_ing[categoria] = categorias_ing.get(categoria, 0) + monto

        # ===== AGRUPAR GASTOS =====
        categorias_gas = {}
        for gasto in gastos:
            categoria = gasto[3]
            monto = float(gasto[2])
            categorias_gas[categoria] = categorias_gas.get(categoria, 0) + monto

        # Crear figura con 2 gráficos
        fig, axs = plt.subplots(1, 2, figsize=(10, 4))

        # Gráfico ingresos
        if categorias_ing:
            axs[0].pie(
                categorias_ing.values(),
                labels=categorias_ing.keys(),
                autopct ='%1.1f%%'
            )
        axs[0].set_title("Ingresos por categoría")

        # Gráfico gastos
        if categorias_gas:
            axs[1].pie(
                categorias_gas.values(),
                labels = categorias_gas.keys(),
                autopct ='%1.1f%%'
            )
        axs[1].set_title("Gastos por categoria")
        plt.tight_layout()

        canvas = FigureCanvasTkAgg(fig, master=self.frame_grafica)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)
    
    def exportar_excel(self):
        ingresos= obtener_ingresos()
        gastos = obtener_gastos()
        
        #aplicar filtro por mes
        mes_seleccionado = self.combo_mes.get()
        
        if mes_seleccionado != "TODOS":
            ingresos=[
                i for i in ingresos
                if i[4].split("-")[1] == mes_seleccionado            
            ]
            gastos =[
                g for g in gastos
                if g[4].split("-")[1] == mes_seleccionado
            ]
            
            wb= Workbook()
            ws = wb.active
            ws.title="Reporte financiero"
            
            #Titulo
            ws["A1"]= "Reporte Financiero"
            ws["A1"].font = Font(size=14, bold=True)
            
            
            # ====== INGRESOS =====
            ws["A3"]= "INGRESOS"
            ws["A3"].font = Font(bold=True)
            
            ws.append(["Descripción", "Monto", "Categoría", "Fecha"])
            
            for ingreso in ingresos:
                ws.append([
                    ingreso[1],
                    float(ingreso[2]),
                    ingreso[3],
                    ingreso[4]
                ])
                #ESPACIO
                fila_actual=ws.max_row + 2
                
                ws[f"A{fila_actual}"] ="GASTOS"
                ws[f"A{fila_actual}"].font =Font(bold=True)
                
            ws.append(["Descripción", "Monto", "Categoría", "Fecha"])
            
            for gasto in gastos:
                ws.append([
                    gasto[1],
                    float(gasto[2]),
                    gasto[3],
                    gasto[4]
                ])
            # ===== TOTALES =====
            total_ingresos = sum(float(i[2]) for i in ingresos)
            total_gastos = sum(float(g[2]) for g in gastos)
            balance = total_ingresos - total_gastos
            
            fila_final = ws.max_row + 2
            
            ws[f"A{fila_final}"]= "TOTAL INGRESOS"
            ws[f"B{fila_final}"]= total_ingresos
            
            ws[f"A{fila_final+1}"]= "TOTAL GASTOS"
            ws[f"B{fila_final+1}"]= total_gastos
            
            ws[f"A{fila_final+2}"]= "BALANCE"
            ws[f"B{fila_final+2}"]= balance
            
            #guardar con fecha automática
            # Guardar usando selector de archivo
            ruta = filedialog.asksaveasfilename(
                defaultextension=".xlsx",
                filetypes=[("Archivos Excel", "*.xlsx")],
                title="Guardar reporte como"
            )

            if ruta:
                wb.save(ruta)
                messagebox.showinfo("Éxito", "Reporte exportado correctamente")
            else:
                messagebox.showwarning("Cancelado", "No se guardó el archivo")