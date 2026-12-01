
# Nombre: Oscar Alejandro Hernández Rodríguez
# Matrícula: 07304488

# Proyecto Final - BakeOps AI

# Fecha: XX-XX-2026


################################################################################
## IMPORTS
################################################################################
##;

import joblib

from flask import Flask
from flask import request
from flask import jsonify

from base_conocimiento import m_BaseConocimiento
from analisis_consultas import m_AnalizarConsultas
from identificacion_entidades import m_IdentificarEntidades
from generacion_respuestas import m_GeneraRespuesta
from historial import m_Historial


################################################################################
## API REST Flask
################################################################################
##;

# Este módulo implementa la API REST requerida para la integración
# de la aplicación web con los componentes de inteligencia artificial.
#
# La API permite:
#
# - Consultar el estado del sistema.
# - Enviar consultas textuales.
#
# En esta etapa se habilita únicamente el chatbot NLP.
#
# Los componentes de visión por computadora permanecerán
# desactivados temporalmente para evitar superar el límite
# de memoria del servidor gratuito de Render.
#
# La arquitectura actual sigue el modelo:
#
# Streamlit
#    │
#    ▼
# Flask API
#    │
#    ▼
# Clasificador de intenciones
#    │
#    ▼
# Identificador de entidades
#    │
#    ▼
# Generador de respuestas
#
# Cada endpoint devuelve resultados en formato JSON.


################################################################################
## Inicialización de componentes NLP
################################################################################
##;

# Se crea la base de conocimientos.

ObjetoBase = (

    m_BaseConocimiento()

)


# Se obtiene el diccionario con la información
# utilizada por BakeOps AI.

BaseConocimientos = (

    ObjetoBase.a3_ObtenerBase()

)


# Se crea el analizador de consultas.
#
# La lista de entrenamiento se envía vacía porque
# el modelo ya fue entrenado previamente en Colab.

Analizador = (

    m_AnalizarConsultas(

        BaseConocimientos,

        []

    )

)


# Se carga el modelo clasificador de intenciones.

Analizador.Modelo = (

    joblib.load(

        "modelo_intenciones.pkl"

    )

)


# Se carga el vectorizador TF-IDF.

Analizador.Vectorizador = (

    joblib.load(

        "vectorizador.pkl"

    )

)


# Se crea el identificador de entidades.

Identificador = (

    m_IdentificarEntidades(

        BaseConocimientos

    )

)


# Se crea el generador de respuestas.

Generador = (

    m_GeneraRespuesta(

        BaseConocimientos

    )

)


# Se crea el historial.

Historial = (

    m_Historial()

)


################################################################################
## Inicialización de la API
################################################################################
##;

app = Flask(

    __name__

)


################################################################################
## Endpoint principal
################################################################################
##;

# Este endpoint muestra información básica
# sobre el estado actual de la API.

@app.route(
            "/",
            methods = ["GET"]
          )

def a0_Inicio():

    return jsonify(

        {

            "status": "ok",

            "sistema": "BakeOps AI",

            "mensaje":
            "API REST en funcionamiento.",

            "chatbot_nlp":
            "disponible",

            "vision":
            "temporalmente desactivada",

            "agente_multimodal":
            "temporalmente desactivado"

        }

    ), 200


################################################################################
## Endpoint de monitoreo
################################################################################
##;

# Este endpoint permite verificar si el sistema
# se encuentra disponible.

@app.route(
            "/health",
            methods = ["GET"]
          )

def a1_Health():

    return jsonify(

        {

            "status": "ok",

            "sistema": "BakeOps AI",

            "chatbot_nlp":
            "disponible"

        }

    ), 200


################################################################################
## Endpoint chatbot NLP
################################################################################
##;

# Recibe una consulta textual.
#
# La consulta se procesa temporalmente mediante:
#
# - Conversión a minúsculas.
# - Eliminación de espacios adicionales.
# - Separación por palabras.
#
# Después se utiliza:
#
# - El clasificador de intenciones.
# - El identificador de entidades.
# - El generador de respuestas.

@app.route(
            "/chat",
            methods = ["POST"]
          )

def a2_Chat():

    try:

        Datos = request.get_json(

            silent = True

        ) or {}


        Consulta = Datos.get(

            "consulta",

            ""

        )


        # Se valida que la consulta sea texto.

        if not isinstance(

            Consulta,

            str

        ):

            return jsonify(

                {

                    "status": "error",

                    "mensaje":
                    "El campo 'consulta' debe contener texto."

                }

            ), 400


        # Se eliminan espacios al inicio y al final.

        Consulta = Consulta.strip()


        # Se valida que la consulta no esté vacía.

        if not Consulta:

            return jsonify(

                {

                    "status": "error",

                    "mensaje":
                    "Escribe una consulta antes de continuar."

                }

            ), 400


        # Procesamiento textual básico.
        #
        # En esta etapa no se utiliza NLTK ni spaCy
        # para reducir el consumo de memoria.

        ConsultaProcesada = (

            Consulta

            .lower()

            .split()

        )


        # Se identifica la intención.

        Intencion = (

            Analizador.a8_AnalizarConsulta(

                ConsultaProcesada

            )

        )


        # Se identifican las entidades.

        Entidades = (

            Identificador.a1_IdentificarEntidades(

                ConsultaProcesada

            )

        )


        # Se genera la respuesta.

        RespuestaGenerada = (

            Generador.a1_GenerarRespuesta(

                Intencion,

                Entidades

            )

        )


        # Se construye el resultado final.

        Resultado = {

            "status": "ok",

            "tipo": "texto",

            "consulta": Consulta,

            "intencion": Intencion,

            "entidades": Entidades,

            "respuesta": RespuestaGenerada

        }


        # Se almacena la consulta en el historial.

        Historial.a1_GuardarHistorial(

            Consulta = Consulta,

            Intencion = Intencion,

            Entidades = Entidades,

            Respuesta = RespuestaGenerada

        )


        return jsonify(

            Resultado

        ), 200


    except Exception as Error:

        app.logger.exception(

            "Error al procesar el endpoint /chat."

        )


        return jsonify(

            {

                "status": "error",

                "tipo_error":
                type(Error).__name__,

                "mensaje":
                str(Error)

            }

        ), 500


################################################################################
## Endpoint clasificador visual
################################################################################
##;

# El componente visual se encuentra desactivado
# temporalmente para evitar superar la memoria
# disponible en la instancia gratuita de Render.

@app.route(
            "/vision",
            methods = ["POST"]
          )

def a3_Vision():

    return jsonify(

        {

            "status": "no_disponible",

            "mensaje":
            "El clasificador visual está temporalmente "
            "desactivado. El chatbot NLP continúa disponible."

        }

    ), 503


################################################################################
## Endpoint agente inteligente
################################################################################
##;

# El agente multimodal se encuentra desactivado
# temporalmente.
#
# El chatbot textual está disponible mediante /chat.

@app.route(
            "/agent",
            methods = ["POST"]
          )

def a4_Agente():

    return jsonify(

        {

            "status": "no_disponible",

            "mensaje":
            "El agente con imágenes está temporalmente "
            "desactivado. Utiliza el chatbot NLP."

        }

    ), 503


################################################################################
## Inicio del servidor
################################################################################
##;

# Esta sección permite ejecutar la API localmente.
#
# En Render se utiliza Gunicorn mediante el comando:
#
# gunicorn --bind 0.0.0.0:$PORT
#          --workers 1
#          --timeout 120
#          flask_api:app

if __name__ == "__main__":

    app.run(

        host = "0.0.0.0",

        port = 5000,

        debug = False

    )
