
import streamlit as st
import pandas as pd

# ---------------------------------------------------------
# DATOS BASE - AQUÍ VA TU BASE DE ALIMENTOS COMPLETA
# ---------------------------------------------------------

datos = [
    ["Manzana", 52, 0.3, 14, 0.2],
    ["Plátano", 89, 1.1, 23, 0.3],
    ["Arroz", 130, 2.4, 28, 0.3],
    ["Pollo", 165, 31, 0, 3.6],
    ["Pasta", 131, 5, 25, 1.1],
    ["Huevo", 155, 13, 1.1, 11],
    ["Leche", 61, 3.2, 4.8, 3.3],
    ["Avena", 389, 17, 66, 7],
    ["Yogur", 63, 5, 7, 2],
]

df = pd.DataFrame(datos, columns=["Alimento", "Kcal", "Proteínas", "Carbohidratos", "Grasas"])

# ---------------------------------------------------------
# APP
# ---------------------------------------------------------

st.title("📘 Generador de Dietas Profesional")
st.write("Descarga tu Excel con todos los alimentos y valores nutricionales.")

st.dataframe(df)

# ---------------------------------------------------------
# CREAR EXCEL
# ---------------------------------------------------------
def generar_excel():
    ruta = "alimentos_completo.xlsx"
    df.to_excel(ruta, index=False)
    return ruta

if st.button("📥 Descargar Excel"):
    archivo = generar_excel()
    with open(archivo, "rb") as f:
        st.download_button(
            label="Descargar archivo Excel",
            data=f,
            file_name="alimentos_completo.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
