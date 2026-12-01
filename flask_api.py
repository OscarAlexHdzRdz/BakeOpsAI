
# Nombre: Oscar Alejandro Hernández Rodríguez
# Matrícula: 07304488

# Proyecto Final - BakeOps AI

# Fecha: XX-XX-2026


################################################################################
## IMPORTS
################################################################################
##;

import os
import tempfile
import joblib

from pathlib import Path

from flask import Flask
from flask import request
from flask import jsonify

from werkzeug.utils import secure_filename

from base_conocimiento import m_BaseConocimiento
from analisis_consultas import m_AnalizarConsultas
from identificacion_entidades import m_IdentificarEntidades
from generacion_respuestas import m_GeneraRespuesta
from historial import m_Historial
from visual import m_Visual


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
# - Analizar imágenes con TensorFlow Lite.
#
# En esta etapa se encuentran habilitados:
#
# - Chatbot NLP.
# - Clasificador visual.
#
# El agente multimodal continuará desactivado temporalmente.
#
# Arquitectura:
#
# Streamlit
#    │
#    ▼
# Flask API
#    │
#    ├─────────────┐
#    ▼             ▼
# Chatbot NLP   Clasificador visual
#                  │
#                  ▼
#        modelo_visual.tflite
#
# Cada endpoint devuelve resultados en formato JSON.


################################################################################
## RUTAS DEL PROYECTO
################################################################################
##;

# Se obtiene la carpeta donde se encuentra flask_api.py.

BASE_DIR = Path(

    __file__

).resolve().parent


# Ruta del modelo de intenciones.

RUTA_MODELO_INTENCIONES = (

    BASE_DIR

    /

    "modelo_intenciones.pkl"

)


# Ruta del vectorizador TF-IDF.

RUTA_VECTORIZADOR = (

    BASE_DIR

    /

    "vectorizador.pkl"

)


# Ruta del modelo visual TensorFlow Lite.

RUTA_MODELO_VISUAL = (

    BASE_DIR

    /

    "modelo_visual.tflite"

)


################################################################################
## INICIALIZACIÓN DE COMPONENTES NLP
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

        RUTA_MODELO_INTENCIONES

    )

)


# Se carga el vectorizador TF-IDF.

Analizador.Vectorizador = (

    joblib.load(

        RUTA_VECTORIZADOR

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
## INICIALIZACIÓN DEL MÓDULO VISUAL
################################################################################
##;

# Se crea el módulo visual.
#
# El archivo modelo_visual.tflite no se carga todavía.
# visual.py lo cargará únicamente cuando se analice
# la primera imagen.

ModuloVisual = (

    m_Visual(

        RutaDataset = None,

        RutaModelo = str(

            RUTA_MODELO_VISUAL

        )

    )

)


################################################################################
## INICIALIZACIÓN DE LA API
################################################################################
##;

app = Flask(

    __name__

)


# Se establece un límite máximo de 10 MB
# para las imágenes recibidas.

app.config[

    "MAX_CONTENT_LENGTH"

] = (

    10

    *

    1024

    *

    1024

)


################################################################################
## CONFIGURACIÓN DE ARCHIVOS
################################################################################
##;

EXTENSIONES_PERMITIDAS = {

    "jpg",

    "jpeg",

    "png"

}


################################################################################
## FUNCIÓN PARA VALIDAR EXTENSIONES
################################################################################
##;

def a0_ExtensionPermitida(

    NombreArchivo

):


    return (

        "."

        in

        NombreArchivo

        and

        NombreArchivo.rsplit(

            ".",

            1

        )[1].lower()

        in

        EXTENSIONES_PERMITIDAS

    )


################################################################################
## FUNCIÓN PARA GUARDAR IMAGEN TEMPORAL
################################################################################
##;

def a0_GuardarImagenTemporal(

    Archivo

):


    # Se limpia el nombre del archivo.

    NombreSeguro = secure_filename(

        Archivo.filename

    )


    if not NombreSeguro:

        raise ValueError(

            "El archivo no tiene un nombre válido."

        )


    # Se valida la extensión.

    if not a0_ExtensionPermitida(

        NombreSeguro

    ):

        raise ValueError(

            "Formato de imagen no permitido. "
            "Utiliza JPG, JPEG o PNG."

        )


    # Se obtiene la extensión del archivo.

    Sufijo = Path(

        NombreSeguro

    ).suffix.lower()


    # Se crea un archivo temporal en Render.

    ArchivoTemporal = tempfile.NamedTemporaryFile(

        delete = False,

        suffix = Sufijo

    )


    RutaTemporal = ArchivoTemporal.name


    ArchivoTemporal.close()


    # Se guarda la imagen recibida.

    Archivo.save(

        RutaTemporal

    )


    return RutaTemporal


################################################################################
## ENDPOINT PRINCIPAL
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
            "disponible",

            "agente_multimodal":
            "temporalmente desactivado"

        }

    ), 200


################################################################################
## ENDPOINT DE MONITOREO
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
            "disponible",

            "vision":
            "disponible"

        }

    ), 200


################################################################################
## ENDPOINT CHATBOT NLP
################################################################################
##;

# Recibe una consulta textual.
#
# Después utiliza:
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
## ENDPOINT CLASIFICADOR VISUAL
################################################################################
##;

# Recibe una imagen mediante multipart/form-data.
#
# La imagen se guarda temporalmente y se analiza
# utilizando modelo_visual.tflite.

@app.route(
            "/vision",
            methods = ["POST"]
          )

def a3_Vision():


    RutaTemporal = None


    try:


        # Se comprueba que la petición incluya
        # un archivo llamado "imagen".

        if "imagen" not in request.files:


            return jsonify(

                {

                    "status": "error",

                    "mensaje":
                    "No se recibió una imagen."

                }

            ), 400


        Archivo = request.files[

            "imagen"

        ]


        # Se valida que el usuario haya
        # seleccionado un archivo.

        if not Archivo.filename:


            return jsonify(

                {

                    "status": "error",

                    "mensaje":
                    "No se seleccionó una imagen."

                }

            ), 400


        # Se guarda la imagen temporalmente.

        RutaTemporal = (

            a0_GuardarImagenTemporal(

                Archivo

            )

        )


        # Se clasifica la imagen.

        ResultadoVisual = (

            ModuloVisual

            .a8_ClasificarImagenConDetalles(

                RutaTemporal

            )

        )


        # Se obtiene la clase detectada.

        ClaseDetectada = (

            ResultadoVisual.get(

                "clase"

            )

        )


        # Se obtiene el nivel de confianza.

        Confianza = (

            ResultadoVisual.get(

                "confianza",

                0.0

            )

        )


        # Se genera una respuesta comprensible
        # para el usuario.

        RespuestaGenerada = (

            f"El producto fue clasificado como "

            f"{ClaseDetectada} "

            f"con una confianza de "

            f"{Confianza * 100:.2f}%."

        )


        # Se construye el resultado final.

        Resultado = {

            "status": "ok",

            "tipo": "visual",

            "archivo":
            Archivo.filename,

            "clase":
            ClaseDetectada,

            "confianza":
            Confianza,

            "probabilidades":
            ResultadoVisual.get(

                "probabilidades",

                {}

            ),

            "respuesta":
            RespuestaGenerada

        }


        # Se almacena la clasificación
        # en el historial.

        Historial.a1_GuardarHistorial(

            Consulta = None,

            Intencion = None,

            Entidades = {},

            Respuesta = RespuestaGenerada,

            Imagen = Archivo.filename,

            ResultadoVisual = ClaseDetectada

        )


        return jsonify(

            Resultado

        ), 200


    except ValueError as Error:


        return jsonify(

            {

                "status": "error",

                "tipo_error":
                type(Error).__name__,

                "mensaje":
                str(Error)

            }

        ), 400


    except Exception as Error:


        app.logger.exception(

            "Error al procesar el endpoint /vision."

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


    finally:


        # Se elimina la imagen temporal después
        # de realizar la clasificación.

        if (

            RutaTemporal

            and

            os.path.exists(

                RutaTemporal

            )

        ):


            os.remove(

                RutaTemporal

            )


################################################################################
## ENDPOINT AGENTE INTELIGENTE
################################################################################
##;

# El agente multimodal se encuentra desactivado
# temporalmente.
#
# El chatbot textual está disponible mediante /chat.
# El clasificador visual está disponible mediante /vision.

@app.route(
            "/agent",
            methods = ["POST"]
          )

def a4_Agente():


    return jsonify(

        {

            "status": "no_disponible",

            "mensaje":
            "El agente multimodal está temporalmente "
            "desactivado. Utiliza /chat o /vision."

        }

    ), 503


################################################################################
## MANEJO DE ARCHIVOS DEMASIADO GRANDES
################################################################################
##;

@app.errorhandler(

    413

)

def a5_ArchivoDemasiadoGrande(

    Error

):


    return jsonify(

        {

            "status": "error",

            "mensaje":
            "La imagen supera el límite permitido de 10 MB."

        }

    ), 413


################################################################################
## INICIO DEL SERVIDOR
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
