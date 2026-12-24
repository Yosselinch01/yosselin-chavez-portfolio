import pandas as pd
import sqlite3
import os

def crear_base_de_datos():
    # Detecta la ruta absoluta de la carpeta donde está este script
    directorio_actual = os.path.dirname(os.path.abspath(__file__))
    archivo_excel = os.path.join(directorio_actual, 'PROYECTO_surtimat.xlsx')
    nombre_bd = os.path.join(directorio_actual, 'surtimat_database.db')
    
    print("========================================")
    print("   MIGRACIÓN DE EXCEL A SQLITE")
    print("========================================")
    print(f"\nBuscando el archivo en esta ruta exacta:\n{archivo_excel}\n")
    
    # Verificación de existencia del archivo
    if not os.path.exists(archivo_excel):
        print("❌ ERROR: El archivo NO se encuentra en esa ruta.")
        print("Solución: Mueve 'PROYECTO_surtimat.xlsx' a la misma carpeta que te indica la ruta de arriba.")
        return

    try:
        # Conectar a la base de datos
        conexion = sqlite3.connect(nombre_bd)
        
        # Leer el Excel forzando el motor openpyxl (específico para .xlsx)
        xls = pd.ExcelFile(archivo_excel, engine='openpyxl')
        
        # Iterar por cada hoja
        for hoja in xls.sheet_names:
            print(f"Procesando hoja: '{hoja}'...")
            df = pd.read_excel(xls, sheet_name=hoja)
            
            # Limpiar nombres de columnas y tabla
            df.columns = [str(c).strip().replace(' ', '_').replace('-', '_') for c in df.columns]
            nombre_tabla = str(hoja).strip().replace(' ', '_')
            
            # Guardar en SQL
            df.to_sql(name=nombre_tabla, con=conexion, if_exists='replace', index=False)
            print(f"  -> Tabla '{nombre_tabla}' guardada.")
            
        conexion.close()
        print(f"\n🚀 ¡Éxito! Tu base de datos se ha creado aquí:\n{nombre_bd}")
        
    except ImportError:
        print("\n❌ ERROR: Te falta la librería para leer archivos .xlsx")
        print("Ejecuta esto en tu terminal de VSC: pip install openpyxl")
    except Exception as e:
        print(f"\n❌ Ocurrió un error inesperado al leer el archivo: {e}")

if __name__ == '__main__':
    crear_base_de_datos()