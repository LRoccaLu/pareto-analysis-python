import pandas as pd
import matplotlib.pyplot as plt
from fpdf import FPDF
import os

# Función para aplicar el Diagrama de Pareto
def aplicar_diagrama_pareto(df):
    df['Valor'] = df['Cantidad'] * df['Precio']
    df = df.sort_values(by='Valor', ascending=False)
    df['Valor Acumulado'] = df['Valor'].cumsum()
    df['Porcentaje Acumulado'] = 100 * df['Valor Acumulado'] / df['Valor'].sum()
    return df

# Función para generar el gráfico de Pareto
def graficar_pareto(df):
    fig, ax1 = plt.subplots(figsize=(10, 6))

    # Gráfico de barras
    ax1.bar(df['Producto'], df['Valor'], alpha=0.7)
    ax1.set_xlabel('Productos')
    ax1.set_ylabel('Valor')
    ax1.tick_params(axis='y')

    # Segundo eje para porcentaje acumulado
    ax2 = ax1.twinx()
    ax2.plot(df['Producto'], df['Porcentaje Acumulado'], marker='o', linewidth=2)
    ax2.set_ylabel('Porcentaje Acumulado (%)')
    ax2.tick_params(axis='y')

    plt.title('Diagrama de Pareto de Productos (Datos Simulados)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('diagrama_pareto.png')
    plt.show()

# Clase para generar el informe en PDF
class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, 'Informe: Análisis de Pareto (Caso Académico)', 0, 1, 'C')

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Página {self.page_no()}', 0, 0, 'C')

    def chapter_title(self, title):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, title, 0, 1, 'L')
        self.ln(2)

    def chapter_body(self, body):
        self.set_font('Arial', '', 12)
        self.multi_cell(0, 10, body)
        self.ln()

    def add_table(self, data_frame):
        self.set_font('Arial', '', 8)
        self.ln(5)

        # Encabezado
        for col in data_frame.columns:
            self.cell(30, 10, col, 1, 0, 'C')
        self.ln()

        # Datos
        for i in range(len(data_frame)):
            for col in data_frame.columns:
                self.cell(30, 10, str(data_frame[col].iloc[i]), 1, 0, 'C')
            self.ln()

# Función para generar nombres de archivo únicos
def get_unique_filename(base_name, extension):
    counter = 1
    unique_name = f"{base_name}.{extension}"
    while os.path.exists(unique_name):
        unique_name = f"{base_name}_{counter}.{extension}"
        counter += 1
    return unique_name

# Función principal
def main():
    num_productos = int(input("¿Cuántos productos desea analizar?: "))
    data = []

    for i in range(num_productos):
        print(f"\nDatos del producto {i + 1}:")
        nombre = input("Nombre del producto: ")
        cantidad = float(input("Cantidad: "))
        precio = float(input("Precio unitario: "))
        data.append([nombre, cantidad, precio])

    df = pd.DataFrame(data, columns=['Producto', 'Cantidad', 'Precio'])
    df_pareto = aplicar_diagrama_pareto(df)

    print("\nResultados del análisis de Pareto:")
    print(df_pareto)

    graficar_pareto(df_pareto)

    pdf = PDF(orientation='L')
    pdf.add_page()

    pdf.chapter_title('Resumen del Análisis')
    pdf.chapter_body(
        'Este informe presenta un análisis de Pareto aplicado a datos simulados, '
        'con fines académicos y demostrativos. El objetivo es identificar los '
        'productos que concentran el mayor impacto económico.'
    )

    pdf.chapter_title('Productos Analizados')
    pdf.add_table(df_pareto)

    pdf.chapter_title('Diagrama de Pareto')
    pdf.image('diagrama_pareto.png', x=30, w=150)

    # Guardar el PDF en el mismo directorio del script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    pdf_output = os.path.join(script_dir, get_unique_filename('informe_pareto_productos', 'pdf'))
    pdf.output(pdf_output)



    print(f'Informe generado correctamente: {pdf_output}')

if __name__ == "__main__":
    main()
