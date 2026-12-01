# Nombre: Oscar Alejandro Hernández Rodríguez
# Matrícula: 07304488

# Proyecto Final - BakeOps AI

# Fecha: XX-XX-2026
#
# IMPORTS
import streamlit as st
import requests
################################################################################
## Aplicación Web Streamlit
################################################################################
##;

# Este módulo implementa la interfaz web de BakeOps AI.
#
# La aplicación permite:
#
# - Realizar consultas al chatbot NLP.
# - Analizar imágenes mediante visión por computadora.
# - Utilizar el agente inteligente.
#
# Arquitectura:
#
# Usuario
#    │
#    ▼
# Streamlit
#    │
#    ▼
# Flask API
#    │
#    ▼
# Agente Inteligente
#
# La interfaz se comunica con la API REST mediante solicitudes HTTP.


import streamlit as st
import requests
from PIL import Image
import tempfile

################################################################################
## Configuración general
################################################################################
##;

st.set_page_config(

    page_title = "BakeOps AI",

    page_icon = "🥖",

    layout = "wide"

)

################################################################################
## Variables de conexión
################################################################################
##;

API_URL = "https://bakeopsai.onrender.com"

################################################################################
## Encabezado principal
################################################################################
##;

st.title("🥖 BakeOps AI")

st.markdown(
    "Sistema inteligente para soporte operativo y control de calidad en panificación."
)

################################################################################
## Sidebar
################################################################################
##;

st.sidebar.title("Estado del sistema")

try:

    Respuesta = requests.get(
        f"{API_URL}/health"
    )

    if Respuesta.status_code == 200:

        st.sidebar.success(
            "API Flask conectada"
        )

    else:

        st.sidebar.error(
            "API no disponible"
        )

except:

    st.sidebar.error(
        "No fue posible conectar con la API"
    )

################################################################################
## Creación de pestañas
################################################################################
##;

TabChatbot, TabVision, TabAgente = st.tabs(

    [

        "Chatbot NLP",

        "Clasificador Visual",

        "Agente Inteligente"

    ]

)

################################################################################
## PESTAÑA 1 - CHATBOT NLP
################################################################################
##;

with TabChatbot:

    st.subheader(
        "Consultas basadas en lenguaje natural"
    )

    Consulta = st.text_input(

        "Escribe tu consulta"

    )

    if st.button(
        "Consultar",
        key="chatbot"
    ):

        try:

            Respuesta = requests.post(

                f"{API_URL}/chat",

                json = {

                    "consulta": Consulta

                }

            )

            Resultado = Respuesta.json()

            st.success(

                Resultado["respuesta"]

            )

        except:

            st.error(

                "No fue posible procesar la consulta."

            )

################################################################################
## PESTAÑA 2 - VISIÓN POR COMPUTADORA
################################################################################
##;

with TabVision:

    st.subheader(
        "Clasificación visual de productos"
    )

    Imagen = st.file_uploader(

        "Seleccione una imagen",

        type = [

            "jpg",

            "jpeg",

            "png"

        ]

    )

    if Imagen is not None:

        st.image(
            Imagen,
            width = 350
        )

        if st.button(
            "Analizar imagen"
        ):

            try:

                Temp = tempfile.NamedTemporaryFile(
                    delete = False,
                    suffix = ".jpg"
                )

                Temp.write(
                    Imagen.read()
                )

                Temp.close()

                Respuesta = requests.post(

                    f"{API_URL}/vision",

                    json = {

                        "imagen": Temp.name

                    }

                )

                Resultado = Respuesta.json()

                st.success(
                    Resultado["respuesta"]
                )

            except:

                st.error(
                    "No fue posible clasificar la imagen."
                )

################################################################################
## PESTAÑA 3 - AGENTE INTELIGENTE
################################################################################
##;

with TabAgente:

    st.subheader(
        "Integración NLP + Visión por Computadora"
    )

    ConsultaAgente = st.text_input(

        "Consulta para el agente"

    )

    ImagenAgente = st.file_uploader(

        "Imagen opcional",

        key = "agente",

        type = [

            "jpg",

            "jpeg",

            "png"

        ]

    )

    if st.button(
        "Ejecutar Agente"
    ):

        try:

            RutaImagen = None

            if ImagenAgente is not None:

                Temp = tempfile.NamedTemporaryFile(
                    delete = False,
                    suffix = ".jpg"
                )

                Temp.write(
                    ImagenAgente.read()
                )

                Temp.close()

                RutaImagen = Temp.name

            Respuesta = requests.post(

                f"{API_URL}/agent",

                json = {

                    "consulta": ConsultaAgente,

                    "imagen": RutaImagen

                }

            )

            Resultado = Respuesta.json()

            st.success(

                Resultado["respuesta"]

            )

        except:

            st.error(

                "No fue posible ejecutar el agente."

            )

################################################################################
## Pie de página
################################################################################
##;

st.markdown("---")

st.caption(
    "BakeOps AI - Proyecto Final MBIA2602"
)
