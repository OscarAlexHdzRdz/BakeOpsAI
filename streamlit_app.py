
# Nombre: Oscar Alejandro Hernández Rodríguez
# Matrícula: 07304488

# Proyecto Final - BakeOps AI

# Fecha: XX-XX-2026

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


################################################################################
## Importación de librerías
################################################################################
##;

import streamlit as st
import requests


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

# URL pública de la API REST Flask desplegada en Render.

API_URL = "https://bakeopsai.onrender.com"


################################################################################
## Encabezado principal
################################################################################
##;

st.title(
    "🥖 BakeOps AI"
)

st.markdown(
    "Sistema inteligente para soporte operativo y "
    "control de calidad en panificación."
)


################################################################################
## Sidebar
################################################################################
##;

st.sidebar.title(
    "Estado del sistema"
)

try:

    RespuestaHealth = requests.get(

        f"{API_URL}/health",

        timeout = 120

    )

    if RespuestaHealth.status_code == 200:

        st.sidebar.success(
            "API Flask conectada"
        )

    else:

        st.sidebar.error(
            f"API no disponible. "
            f"Código HTTP: {RespuestaHealth.status_code}"
        )

        st.sidebar.code(
            RespuestaHealth.text
        )

except requests.exceptions.Timeout:

    st.sidebar.warning(
        "La API está tardando en iniciar. "
        "Espera unos segundos y recarga la página."
    )

except requests.exceptions.RequestException as Error:

    st.sidebar.error(
        "No fue posible conectar con la API."
    )

    st.sidebar.caption(
        str(Error)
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

        key = "chatbot"

    ):

        if not Consulta.strip():

            st.warning(
                "Escribe una consulta antes de continuar."
            )

        else:

            try:

                with st.spinner(
                    "Procesando consulta..."
                ):

                    Respuesta = requests.post(

                        f"{API_URL}/chat",

                        json = {

                            "consulta": Consulta.strip()

                        },

                        timeout = 120

                    )


                if Respuesta.status_code == 200:

                    Resultado = Respuesta.json()

                    st.success(

                        Resultado.get(

                            "respuesta",

                            "La API no devolvió una respuesta."

                        )

                    )

                    with st.expander(
                        "Detalles de la respuesta"
                    ):

                        st.json(
                            Resultado
                        )


                else:

                    st.error(

                        f"Error HTTP "
                        f"{Respuesta.status_code}"

                    )

                    try:

                        ErrorAPI = Respuesta.json()

                        st.error(

                            ErrorAPI.get(

                                "mensaje",

                                "La API no proporcionó "
                                "información sobre el error."

                            )

                        )

                        st.json(
                            ErrorAPI
                        )

                    except ValueError:

                        st.code(
                            Respuesta.text
                        )


            except requests.exceptions.Timeout:

                st.error(
                    "La API tardó demasiado en responder."
                )


            except requests.exceptions.ConnectionError as Error:

                st.error(
                    "No fue posible establecer conexión "
                    "con la API Flask."
                )

                st.exception(
                    Error
                )


            except requests.exceptions.RequestException as Error:

                st.error(
                    "Ocurrió un error durante "
                    "la solicitud HTTP."
                )

                st.exception(
                    Error
                )


            except ValueError as Error:

                st.error(
                    "La respuesta de la API no tiene "
                    "un formato JSON válido."
                )

                st.exception(
                    Error
                )


            except Exception as Error:

                st.error(
                    "Se produjo un error inesperado."
                )

                st.exception(
                    Error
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

                with st.spinner(
                    "Analizando imagen..."
                ):

                    Archivos = {

                        "imagen": (

                            Imagen.name,

                            Imagen.getvalue(),

                            Imagen.type

                        )

                    }


                    Respuesta = requests.post(

                        f"{API_URL}/vision",

                        files = Archivos,

                        timeout = 120

                    )


                if Respuesta.status_code == 200:

                    Resultado = Respuesta.json()

                    st.success(

                        Resultado.get(

                            "respuesta",

                            "La imagen fue procesada."

                        )

                    )


                    with st.expander(
                        "Detalles de la clasificación"
                    ):

                        st.json(
                            Resultado
                        )


                else:

                    st.error(

                        f"Error HTTP "
                        f"{Respuesta.status_code}"

                    )

                    try:

                        ErrorAPI = Respuesta.json()

                        st.error(

                            ErrorAPI.get(

                                "mensaje",

                                "La API no proporcionó "
                                "información sobre el error."

                            )

                        )

                        st.json(
                            ErrorAPI
                        )

                    except ValueError:

                        st.code(
                            Respuesta.text
                        )


            except requests.exceptions.Timeout:

                st.error(
                    "La API tardó demasiado "
                    "en analizar la imagen."
                )


            except requests.exceptions.ConnectionError as Error:

                st.error(
                    "No fue posible establecer conexión "
                    "con la API Flask."
                )

                st.exception(
                    Error
                )


            except requests.exceptions.RequestException as Error:

                st.error(
                    "Ocurrió un error durante "
                    "la solicitud HTTP."
                )

                st.exception(
                    Error
                )


            except Exception as Error:

                st.error(
                    "No fue posible clasificar la imagen."
                )

                st.exception(
                    Error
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

        if (

            not ConsultaAgente.strip()

            and

            ImagenAgente is None

        ):

            st.warning(
                "Introduce una consulta, "
                "una imagen o ambas."
            )


        else:

            try:

                Datos = {

                    "consulta":
                    ConsultaAgente.strip()

                }


                Archivos = None


                if ImagenAgente is not None:

                    Archivos = {

                        "imagen": (

                            ImagenAgente.name,

                            ImagenAgente.getvalue(),

                            ImagenAgente.type

                        )

                    }


                with st.spinner(
                    "Ejecutando agente inteligente..."
                ):

                    Respuesta = requests.post(

                        f"{API_URL}/agent",

                        data = Datos,

                        files = Archivos,

                        timeout = 120

                    )


                if Respuesta.status_code == 200:

                    Resultado = Respuesta.json()

                    st.success(

                        Resultado.get(

                            "respuesta",

                            "Solicitud procesada."

                        )

                    )


                    with st.expander(
                        "Detalles del agente"
                    ):

                        st.json(
                            Resultado
                        )


                else:

                    st.error(

                        f"Error HTTP "
                        f"{Respuesta.status_code}"

                    )

                    try:

                        ErrorAPI = Respuesta.json()

                        st.error(

                            ErrorAPI.get(

                                "mensaje",

                                "La API no proporcionó "
                                "información sobre el error."

                            )

                        )

                        st.json(
                            ErrorAPI
                        )

                    except ValueError:

                        st.code(
                            Respuesta.text
                        )


            except requests.exceptions.Timeout:

                st.error(
                    "La API tardó demasiado "
                    "en ejecutar el agente."
                )


            except requests.exceptions.ConnectionError as Error:

                st.error(
                    "No fue posible establecer conexión "
                    "con la API Flask."
                )

                st.exception(
                    Error
                )


            except requests.exceptions.RequestException as Error:

                st.error(
                    "Ocurrió un error durante "
                    "la solicitud HTTP."
                )

                st.exception(
                    Error
                )


            except Exception as Error:

                st.error(
                    "No fue posible ejecutar el agente."
                )

                st.exception(
                    Error
                )


################################################################################
## Pie de página
################################################################################
##;

st.markdown(
    "---"
)

st.caption(
    "BakeOps AI - Proyecto Final MBIA2602"
)
