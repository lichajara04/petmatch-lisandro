import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="PetMatch",
    page_icon="🐾"
)

st.title("🐾 PetMatch")
st.subheader("E-Commerce de Productos para Mascotas")

if "productos" not in st.session_state:
    st.session_state.productos = []

st.header("Agregar Producto")

with st.form("form_producto"):

    id_producto = st.number_input(
        "ID Producto",
        min_value=1,
        step=1
    )

    nombre = st.text_input(
        "Nombre del Producto"
    )

    categoria = st.selectbox(
        "Categoría",
        ["Accesorio",
         "Juguete",
         "Alimento",
         "Higiene"]
    )

    precio = st.number_input(
        "Precio",
        min_value=0.0
    )

    stock = st.number_input(
        "Stock",
        min_value=0,
        step=1
    )

    especie = st.selectbox(
        "Mascota",
        ["Perro",
         "Gato",
         "Ave",
         "Otra"]
    )

    personalizable = st.checkbox(
        "Producto Personalizable"
    )

    guardar = st.form_submit_button(
        "Guardar Producto"
    )

    if guardar:

        producto = {
            "idProducto": int(id_producto),
            "nombreProducto": nombre,
            "categoria": categoria,
            "precio": precio,
            "stock": stock,
            "especieMascota": especie,
            "personalizable": personalizable
        }

        st.session_state.productos.append(
            producto
        )

        st.success(
            "Producto agregado correctamente"
        )

st.header("Catálogo")

if len(st.session_state.productos) > 0:

    df = pd.DataFrame(
        st.session_state.productos
    )

    st.dataframe(df)

    total = 0

    for producto in st.session_state.productos:
        total += (
            producto["precio"]
            * producto["stock"]
        )

    st.info(
        f"Valor total del inventario: ${total}"
    )

    st.info(
        f"Cantidad de productos: {len(st.session_state.productos)}"
    )

else:
    st.warning(
        "Todavía no hay productos cargados."
    )

st.header("Registro Principal")

st.markdown("""
### ProductoMascota

- idProducto (Entero)
- nombreProducto (Cadena)
- categoria (Cadena)
- precio (Real)
- stock (Entero)
- especieMascota (Cadena)
- personalizable (Booleano)
""")

st.header("Clave Principal")

st.success(
    "La clave principal es idProducto porque identifica de forma única cada producto."
)