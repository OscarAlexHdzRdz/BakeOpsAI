
# Nombre: Oscar Alejandro Hernández Rodríguez
# Matrícula: 07304488

# Proyecto Final - BakeOps AI

# Fecha: XX-XX-2026


################################################################################
## IMPORTS
################################################################################
##;

import os
import json
import tempfile

from pathlib import Path

import joblib
import tensorflow as tf

from flask import Flask
from flask import request
from flask import jsonify

from werkzeug.utils import secure_filename


################################################################################
## IMPORTS DE MÓDULOS DE BAKEOPS AI
################################################################################
##;

from base_conocimiento import m_BaseConocimiento

from procesamiento import m_ProcesaConsulta

from analisis_consultas import m_AnalizarConsultas

from identificacion_entidades import m_IdentificarEntidades

from generacion_respuestas import m_GeneraRespuesta

from visual import m_Visual

from historial import m_Historial

from agente_inteligente import m_AgenteInteligente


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
# - Analizar imágenes.
# - Utilizar el agente inteligente.
#
# Arquitectura:
#
# Streamlit
#    │
#    ▼
# Flask API
#    │
#    ▼
# Agente Inteligente
#    │
# ┌──┴─────────┐
# │            │
# ▼            ▼
# NLP       Visión
#
# Cada endpoint devuelve resultados en formato JSON.


################################################################################
## RUTAS DE ARCHIVOS
################################################################################
##;

# Se obtiene la carpeta donde se encuentra flask_api.py.

BASE_DIR = Path(
    __file__
).resolve().parent


# Ruta del modelo de clasificación de intenciones.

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


# Ruta del modelo visual entrenado.

RUTA_MODELO_VISUAL = (

    BASE_DIR

    /

    "modelo_visual.keras"

)


# Ruta opcional del archivo con los nombres
# y el orden de las clases visuales.

RUTA_CLASES_VISUAL = (

    BASE_DIR

    /

    "clases_visual.json"

)


################################################################################
## VERIFICACIÓN DE ARCHIVOS REQUERIDOS
################################################################################
##;

ARCHIVOS_REQUERIDOS = [

    RUTA_MODELO_INTENCIONES,

    RUTA_VECTORIZADOR,

    RUTA_MODELO_VISUAL

]


for RutaArchivo in ARCHIVOS_REQUERIDOS:

    if not RutaArchivo.exists():

        raise FileNotFoundError(

            f"No se encontró el archivo requerido: "
            f"{RutaArchivo}"

        )


################################################################################
## INICIALIZACIÓN DE LA BASE DE CONOCIMIENTOS
################################################################################
##;

# Se crea el objeto que contiene la base
# de conocimientos de BakeOps AI.

ObjetoBaseConocimiento = (

    m_BaseConocimiento()

)


# Se obtiene el diccionario con la información
# de producción, recetas, calidad e inventarios.

BaseConocimientos = (

    ObjetoBaseConocimiento.a3_ObtenerBase()

)


print(

    "Base de conocimientos cargada correctamente."

)


################################################################################
## INICIALIZACIÓN DEL PROCESADOR DE TEXTO
################################################################################
##;

# Se crea el módulo encargado de:
#
# - Normalización.
# - Tokenización.
# - Eliminación de stopwords.
# - Lematización.

Procesador = (

    m_ProcesaConsulta()

)


print(

    "Procesador NLP inicializado correctamente."

)


################################################################################
## INICIALIZACIÓN DEL ANALIZADOR DE CONSULTAS
################################################################################
##;

# Se crea el clasificador de intenciones.
#
# DatosEntrenamiento se envía vacío porque en producción
# se cargará el modelo previamente entrenado.

Analizador = (

    m_AnalizarConsultas(

        BaseConocimientos = BaseConocimientos,

        DatosEntrenamiento = []

    )

)


# Se carga el clasificador de intenciones entrenado.

Analizador.Modelo = joblib.load(

    RUTA_MODELO_INTENCIONES

)


# Se carga el vectorizador TF-IDF entrenado.

Analizador.Vectorizador = joblib.load(

    RUTA_VECTORIZADOR

)


print(

    "Modelo de intenciones cargado correctamente."

)


print(

    "Vectorizador TF-IDF cargado correctamente."

)


################################################################################
## INICIALIZACIÓN DEL IDENTIFICADOR DE ENTIDADES
################################################################################
##;

# Se crea el módulo encargado de reconocer:
#
# - Productos.
# - Ingredientes.
# - Áreas.
# - Procesos.
# - Documentos.
# - Unidades.

Identificador = (

    m_IdentificarEntidades(

        BaseConocimientos

    )

)


print(

    "Identificador de entidades inicializado correctamente."

)


################################################################################
## INICIALIZACIÓN DEL GENERADOR DE RESPUESTAS
################################################################################
##;

# Se crea el módulo encargado de preparar
# las respuestas para el usuario.

Generador = (

    m_GeneraRespuesta(

        BaseConocimientos

    )

)


print(

    "Generador de respuestas inicializado correctamente."

)


################################################################################
## INICIALIZACIÓN DEL MÓDULO VISUAL
################################################################################
##;

# En producción no se utilizará el dataset para entrenar.
# Únicamente se cargará el modelo ya entrenado.

ModuloVisual = (

    m_Visual(

        RutaDataset = None

    )

)


# Se carga el modelo visual almacenado
# en modelo_visual.keras.

ModuloVisual.Modelo = (

    tf.keras.models.load_model(

        RUTA_MODELO_VISUAL

    )

)


################################################################################
## CARGA DE CLASES VISUALES
################################################################################
##;

# El orden de las clases debe ser exactamente
# el mismo que TrainDataset.class_names durante
# el entrenamiento del modelo visual.

if RUTA_CLASES_VISUAL.exists():

    with open(

        RUTA_CLASES_VISUAL,

        "r",

        encoding = "utf-8"

    ) as ArchivoClases:

        ModuloVisual.Clases = (

            json.load(

                ArchivoClases

            )

        )


    print(

        "Clases visuales cargadas desde "
        "clases_visual.json."

    )


else:

    # Este orden corresponde al orden alfabético utilizado
    # normalmente por image_dataset_from_directory.
    #
    # Debes comprobar en Colab que coincida con:
    #
    # print(ModuloVisual.TrainDataset.class_names)

    ModuloVisual.Clases = [

        "Deforme",

        "Normal",

        "Sobrehorneado",

        "Subhorneado"

    ]


    print(

        "ADVERTENCIA: no existe clases_visual.json."

    )


    print(

        "Se utilizará el orden de clases visuales:",

        ModuloVisual.Clases

    )


print(

    "Modelo visual cargado correctamente."

)


################################################################################
## INICIALIZACIÓN DEL HISTORIAL
################################################################################
##;

# Se crea el historial de consultas.
#
# El historial se conservará en memoria mientras
# la instancia de Render permanezca activa.

Historial = (

    m_Historial()

)


print(

    "Historial inicializado correctamente."

)


################################################################################
## INICIALIZACIÓN DEL AGENTE INTELIGENTE
################################################################################
##;

# Se crea el agente inteligente y se conectan
# todos los componentes del sistema.

Agente = (

    m_AgenteInteligente(

        Procesador = Procesador,

        Analizador = Analizador,

        Identificador = Identificador,

        Generador = Generador,

        ModuloVisual = ModuloVisual

    )

)


print(

    "Agente inteligente inicializado correctamente."

)


print(

    "BakeOps AI inicializado correctamente."

)


################################################################################
## INICIALIZACIÓN DE LA API
################################################################################
##;

app = Flask(

    __name__

)


# Tamaño máximo permitido para una imagen:
# 10 megabytes.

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
## CONFIGURACIÓN DE ARCHIVOS PERMITIDOS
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

    # Se limpia el nombre enviado por el usuario.

    NombreSeguro = secure_filename(

        Archivo.filename

    )


    if not NombreSeguro:

        raise ValueError(

            "El archivo no tiene un nombre válido."

        )


    if not a0_ExtensionPermitida(

        NombreSeguro

    ):

        raise ValueError(

            "La extensión de la imagen no está permitida."

        )


    Sufijo = Path(

        NombreSeguro

    ).suffix.lower()


    # Se crea un archivo temporal dentro del servidor Flask.

    Temporal = tempfile.NamedTemporaryFile(

        delete = False,

        suffix = Sufijo

    )


    RutaImagen = Temporal.name


    Temporal.close()


    # Se guarda el contenido recibido desde Streamlit.

    Archivo.save(

        RutaImagen

    )


    return RutaImagen


################################################################################
## ENDPOINT PRINCIPAL
################################################################################
##;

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

            "endpoints": [

                "/health",

                "/chat",

                "/vision",

                "/agent"

            ]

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

            "agente_inicializado":
            Agente is not None,

            "modelo_texto_cargado":
            Analizador.Modelo is not None,

            "modelo_visual_cargado":
            ModuloVisual.Modelo is not None

        }

    ), 200


################################################################################
## ENDPOINT CHATBOT NLP
################################################################################
##;

# Recibe una consulta textual y utiliza el agente
# inteligente para procesarla mediante NLP.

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


        if not isinstance(

            Consulta,

            str

        ):

            return jsonify(

                {

                    "status": "error",

                    "mensaje":
                    "El campo 'consulta' debe ser texto."

                }

            ), 400


        Consulta = Consulta.strip()


        if not Consulta:

            return jsonify(

                {

                    "status": "error",

                    "mensaje":
                    "El campo 'consulta' está vacío."

                }

            ), 400


        app.logger.info(

            "Consulta recibida en /chat."

        )


        Resultado = (

            Agente.a3_ProcesarSolicitud(

                Consulta = Consulta

            )

        )


        if not isinstance(

            Resultado,

            dict

        ):

            raise TypeError(

                "El agente no devolvió un diccionario."

            )


        Historial.a1_GuardarHistorial(

            Consulta = Consulta,

            Intencion = Resultado.get(

                "intencion"

            ),

            Entidades = Resultado.get(

                "entidades",

                {}

            ),

            Respuesta = Resultado.get(

                "respuesta"

            )

        )


        app.logger.info(

            "Consulta procesada correctamente."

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

# Recibe una imagen enviada por Streamlit
# utilizando multipart/form-data.

@app.route(

    "/vision",

    methods = ["POST"]

)

def a3_Vision():

    RutaImagen = None


    try:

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


        if not Archivo.filename:

            return jsonify(

                {

                    "status": "error",

                    "mensaje":
                    "No se seleccionó una imagen."

                }

            ), 400


        RutaImagen = (

            a0_GuardarImagenTemporal(

                Archivo

            )

        )


        Resultado = (

            Agente.a3_ProcesarSolicitud(

                RutaImagen = RutaImagen

            )

        )


        if not isinstance(

            Resultado,

            dict

        ):

            raise TypeError(

                "El agente no devolvió un diccionario."

            )


        Historial.a1_GuardarHistorial(

            Consulta = None,

            Intencion = None,

            Entidades = {},

            Respuesta = Resultado.get(

                "respuesta"

            ),

            Imagen = Archivo.filename,

            ResultadoVisual = Resultado.get(

                "resultado_visual"

            )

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

        if (

            RutaImagen

            and

            os.path.exists(

                RutaImagen

            )

        ):

            os.remove(

                RutaImagen

            )


################################################################################
## ENDPOINT AGENTE INTELIGENTE
################################################################################
##;

# Este endpoint puede recibir:
#
# - Solo texto.
# - Solo imagen.
# - Texto e imagen.
#
# El texto se recibe desde request.form.
# La imagen se recibe desde request.files.

@app.route(

    "/agent",

    methods = ["POST"]

)

def a4_Agente():

    RutaImagen = None


    try:

        Consulta = request.form.get(

            "consulta",

            ""

        )


        if isinstance(

            Consulta,

            str

        ):

            Consulta = Consulta.strip()


        Archivo = request.files.get(

            "imagen"

        )


        if (

            Archivo is not None

            and

            Archivo.filename

        ):

            RutaImagen = (

                a0_GuardarImagenTemporal(

                    Archivo

                )

            )


        if (

            not Consulta

            and

            RutaImagen is None

        ):

            return jsonify(

                {

                    "status": "error",

                    "mensaje":
                    "Debes enviar texto, una imagen o ambos."

                }

            ), 400


        Resultado = (

            Agente.a3_ProcesarSolicitud(

                Consulta = (

                    Consulta

                    if Consulta

                    else None

                ),

                RutaImagen = RutaImagen

            )

        )


        if not isinstance(

            Resultado,

            dict

        ):

            raise TypeError(

                "El agente no devolvió un diccionario."

            )


        Historial.a1_GuardarHistorial(

            Consulta = (

                Consulta

                if Consulta

                else None

            ),

            Intencion = Resultado.get(

                "intencion"

            ),

            Entidades = Resultado.get(

                "entidades",

                {}

            ),

            Respuesta = Resultado.get(

                "respuesta"

            ),

            Imagen = (

                Archivo.filename

                if (

                    Archivo is not None

                    and

                    Archivo.filename

                )

                else None

            ),

            ResultadoVisual = Resultado.get(

                "resultado_visual"

            )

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

            "Error al procesar el endpoint /agent."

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

        if (

            RutaImagen

            and

            os.path.exists(

                RutaImagen

            )

        ):

            os.remove(

                RutaImagen

            )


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
# En Render la API será iniciada por Gunicorn utilizando:
#
# gunicorn --timeout 180 flask_api:app

if __name__ == "__main__":

    app.run(

        host = "0.0.0.0",

        port = 5000,

        debug = False

    )
