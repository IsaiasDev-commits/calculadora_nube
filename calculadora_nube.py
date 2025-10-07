import tkinter as tk
from tkinter import ttk, messagebox

class CloudCostCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora Avanzada de Costos en la Nube")
        self.root.geometry("600x500")
        self.root.resizable(True, True)
        
        # Configurar estilo moderno
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Configurar colores
        self.bg_color = "#f0f5ff"
        self.accent_color = "#2c5aa0"
        self.highlight_color = "#4a7bc8"
        self.text_color = "#333333"
        
        self.root.configure(bg=self.bg_color)
        
        # Precios de ejemplo (en USD)
        self.prices = {
            "storage": 0.023,  # Precio por GB
            "instance": 0.0416,  # Precio por hora
            "data_transfer": 0.09  # Precio por GB
        }
        
        # Frame principal
        self.main_frame = tk.Frame(self.root, bg=self.bg_color, padx=20, pady=20)
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Crear la interfaz gráfica
        self.create_widgets()
        
    def create_widgets(self):
        # Título
        title_frame = tk.Frame(self.main_frame, bg=self.bg_color)
        title_frame.pack(fill=tk.X, pady=(0, 20))
        
        tk.Label(title_frame, text="Calculadora de Costos en la Nube", 
                font=("Arial", 20, "bold"), fg=self.accent_color, bg=self.bg_color).pack()
        
        tk.Label(title_frame, text="Estime los costos de su infraestructura en la nube", 
                font=("Arial", 12), fg=self.text_color, bg=self.bg_color).pack(pady=(5, 0))
        
        # Frame de entrada de datos
        input_frame = tk.Frame(self.main_frame, bg=self.bg_color)
        input_frame.pack(fill=tk.X, pady=10)
        
        # Entrada para almacenamiento
        storage_frame = tk.Frame(input_frame, bg=self.bg_color)
        storage_frame.pack(fill=tk.X, pady=8)
        
        tk.Label(storage_frame, text="Almacenamiento (GB):", 
                font=("Arial", 11, "bold"), fg=self.text_color, bg=self.bg_color, 
                width=25, anchor="w").pack(side=tk.LEFT)
        
        self.storage_entry = tk.Entry(storage_frame, font=("Arial", 11), 
                                     relief=tk.SOLID, bd=1, width=15)
        self.storage_entry.pack(side=tk.LEFT, padx=(10, 0))
        self.storage_entry.insert(0, "0")
        
        # Entrada para instancias
        instance_frame = tk.Frame(input_frame, bg=self.bg_color)
        instance_frame.pack(fill=tk.X, pady=8)
        
        tk.Label(instance_frame, text="Horas de Instancia EC2:", 
                font=("Arial", 11, "bold"), fg=self.text_color, bg=self.bg_color, 
                width=25, anchor="w").pack(side=tk.LEFT)
        
        self.instance_entry = tk.Entry(instance_frame, font=("Arial", 11), 
                                      relief=tk.SOLID, bd=1, width=15)
        self.instance_entry.pack(side=tk.LEFT, padx=(10, 0))
        self.instance_entry.insert(0, "0")
        
        # Entrada para transferencia de datos
        data_transfer_frame = tk.Frame(input_frame, bg=self.bg_color)
        data_transfer_frame.pack(fill=tk.X, pady=8)
        
        tk.Label(data_transfer_frame, text="Transferencia de Datos (GB):", 
                font=("Arial", 11, "bold"), fg=self.text_color, bg=self.bg_color, 
                width=25, anchor="w").pack(side=tk.LEFT)
        
        self.data_transfer_entry = tk.Entry(data_transfer_frame, font=("Arial", 11), 
                                           relief=tk.SOLID, bd=1, width=15)
        self.data_transfer_entry.pack(side=tk.LEFT, padx=(10, 0))
        self.data_transfer_entry.insert(0, "0")
        
        # Frame de botones
        button_frame = tk.Frame(self.main_frame, bg=self.bg_color)
        button_frame.pack(fill=tk.X, pady=20)
        
        # Botón para calcular
        self.calculate_button = tk.Button(button_frame, text="Calcular Costos", 
                                         font=("Arial", 12, "bold"), 
                                         bg=self.accent_color, fg="white",
                                         relief=tk.FLAT, bd=0, padx=20, pady=10,
                                         command=self.calculate_cost, cursor="hand2")
        self.calculate_button.pack(pady=5)
        
        # Botón para limpiar
        self.clear_button = tk.Button(button_frame, text="Limpiar Campos", 
                                     font=("Arial", 10), 
                                     bg="#e0e0e0", fg=self.text_color,
                                     relief=tk.FLAT, bd=0, padx=15, pady=5,
                                     command=self.clear_fields, cursor="hand2")
        self.clear_button.pack(pady=5)
        
        # Frame de resultados
        result_frame = tk.Frame(self.main_frame, bg=self.bg_color)
        result_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Etiqueta para mostrar el costo total
        self.result_label = tk.Label(result_frame, text="Costo Total: $0.00", 
                                    font=("Arial", 18, "bold"), fg=self.accent_color, 
                                    bg=self.bg_color, pady=10)
        self.result_label.pack()
        
        # Frame para mostrar el desglose de costos
        breakdown_frame = tk.Frame(result_frame, bg=self.bg_color)
        breakdown_frame.pack(fill=tk.X, pady=10)
        
        self.breakdown_label = tk.Label(breakdown_frame, text="", 
                                       font=("Arial", 10), fg=self.text_color, 
                                       bg=self.bg_color, justify=tk.LEFT)
        self.breakdown_label.pack()
        
        # Información de precios
        price_info_frame = tk.Frame(self.main_frame, bg="#e8f0fe", relief=tk.GROOVE, bd=1)
        price_info_frame.pack(fill=tk.X, pady=(20, 0))
        
        price_info_text = "Precios de referencia (USD):\n" \
                         "- Almacenamiento: $0.023 por GB\n" \
                         "- Instancia EC2: $0.0416 por hora\n" \
                         "- Transferencia de datos: $0.09 por GB"
        
        tk.Label(price_info_frame, text=price_info_text, 
                font=("Arial", 9), fg=self.text_color, bg="#e8f0fe", 
                justify=tk.LEFT, padx=10, pady=10).pack()
        
        # Configurar eventos para mejorar la interactividad
        self.calculate_button.bind("<Enter>", lambda e: self.calculate_button.config(bg=self.highlight_color))
        self.calculate_button.bind("<Leave>", lambda e: self.calculate_button.config(bg=self.accent_color))
        
        self.clear_button.bind("<Enter>", lambda e: self.clear_button.config(bg="#d0d0d0"))
        self.clear_button.bind("<Leave>", lambda e: self.clear_button.config(bg="#e0e0e0"))
        
        # Vincular el evento de tecla Enter al cálculo
        self.root.bind('<Return>', lambda event: self.calculate_cost())
        
    def calculate_cost(self):
        try:
            # Obtener los valores de las entradas
            storage = float(self.storage_entry.get())
            instance_hours = float(self.instance_entry.get())
            data_transfer = float(self.data_transfer_entry.get())
            
            # Calcular el costo
            storage_cost = storage * self.prices["storage"]
            instance_cost = instance_hours * self.prices["instance"]
            data_transfer_cost = data_transfer * self.prices["data_transfer"]
            
            total_cost = storage_cost + instance_cost + data_transfer_cost
            
            # Mostrar el resultado
            self.result_label.config(text=f"Costo Total: ${total_cost:.2f}")
            
            # Mostrar desglose
            breakdown_text = f"Desglose de costos:\n" \
                            f"  • Almacenamiento: ${storage_cost:.2f}\n" \
                            f"  • Instancias EC2: ${instance_cost:.2f}\n" \
                            f"  • Transferencia de datos: ${data_transfer_cost:.2f}"
            
            self.breakdown_label.config(text=breakdown_text)
            
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese valores numéricos válidos en todos los campos.")
    
    def clear_fields(self):
        self.storage_entry.delete(0, tk.END)
        self.storage_entry.insert(0, "0")
        self.instance_entry.delete(0, tk.END)
        self.instance_entry.insert(0, "0")
        self.data_transfer_entry.delete(0, tk.END)
        self.data_transfer_entry.insert(0, "0")
        self.result_label.config(text="Costo Total: $0.00")
        self.breakdown_label.config(text="")

if __name__ == "__main__":
    root = tk.Tk()
    app = CloudCostCalculator(root)
    root.mainloop()
