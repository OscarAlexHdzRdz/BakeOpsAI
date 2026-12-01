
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

# Este módulo implementa la API REST requerida para
# la integración de la aplicación web con los
# componentes de inteligencia artificial.
#
# La API permite:
#
# - Consultar el estado del sistema.
# - Enviar consultas textuales.
# - Analizar imágenes.
# - Ejecutar el agente inteligente.
#
# Arquitectura:
#
# Streamlit
#    │
#    ▼
# Flask API
#    │
#    ├──────────────────────┐
#    │                      │
#    ▼                      ▼
# Chatbot NLP          Clasificador Visual
#    │                      │
#    ▼                      ▼
# Modelo NLP        modelo_visual.tflite
#    │                      │
#    └──────────┬───────────┘
#               ▼
#       Agente Inteligente
#
# Cada endpoint devuelve resultados en formato JSON.


################################################################################
## RUTAS DEL PROYECTO
################################################################################
##;

BASE_DIR = Path(

    __file__

).resolve().parent


RUTA_MODELO_INTENCIONES = (

    BASE_DIR

    /

    "modelo_intenciones.pkl"

)


RUTA_VECTORIZADOR = (

    BASE_DIR

    /

    "vectorizador.pkl"

)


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


BaseConocimientos = (

    ObjetoBase.a3_ObtenerBase()

)


# Se crea el analizador de consultas.

Analizador = (

    m_AnalizarConsultas(

        BaseConocimientos,

        []

    )

)


# Se carga el modelo de intenciones.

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

# El objeto se crea durante el inicio.
#
# El archivo modelo_visual.tflite se carga
# únicamente cuando sea necesario realizar
# una clasificación.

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

            "Formato de imagen no permitido. "
            "Utiliza JPG, JPEG o PNG."

        )


    Sufijo = Path(

        NombreSeguro

    ).suffix.lower()


    ArchivoTemporal = tempfile.NamedTemporaryFile(

        delete = False,

        suffix = Sufijo

    )


    RutaTemporal = ArchivoTemporal.name


    ArchivoTemporal.close()


    Archivo.save(

        RutaTemporal

    )


    return RutaTemporal


################################################################################
## FUNCIÓN PARA PROCESAR TEXTO
################################################################################
##;

def a0_ProcesarTexto(

    Consulta

):


    ConsultaProcesada = (

        Consulta

        .lower()

        .strip()

        .split()

    )


    Intencion = (

        Analizador.a8_AnalizarConsulta(

            ConsultaProcesada

        )

    )


    Entidades = (

        Identificador.a1_IdentificarEntidades(

            ConsultaProcesada

        )

    )


    RespuestaGenerada = (

        Generador.a1_GenerarRespuesta(

            Intencion,

            Entidades

        )

    )


    return (

        Intencion,

        Entidades,

        RespuestaGenerada

    )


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

            "sistema":
            "BakeOps AI",

            "mensaje":
            "API REST en funcionamiento.",

            "chatbot_nlp":
            "disponible",

            "vision":
            "disponible",

            "agente_multimodal":
            "disponible"

        }

    ), 200


################################################################################
## ENDPOINT DE MONITOREO
################################################################################
##;

@app.route(
            "/health",
            methods = ["GET"]
          )

def a1_Health():


    return jsonify(

        {

            "status":
            "ok",

            "sistema":
            "BakeOps AI",

            "chatbot_nlp":
            "disponible",

            "vision":
            "disponible",

            "agente_multimodal":
            "disponible"

        }

    ), 200


################################################################################
## ENDPOINT CHATBOT NLP
################################################################################
##;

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

                    "status":
                    "error",

                    "mensaje":
                    "El campo 'consulta' debe contener texto."

                }

            ), 400


        Consulta = Consulta.strip()


        if not Consulta:


            return jsonify(

                {

                    "status":
                    "error",

                    "mensaje":
                    "Escribe una consulta antes de continuar."

                }

            ), 400


        (

            Intencion,

            Entidades,

            RespuestaGenerada

        ) = a0_ProcesarTexto(

            Consulta

        )


        Resultado = {

            "status":
            "ok",

            "tipo":
            "texto",

            "consulta":
            Consulta,

            "intencion":
            Intencion,

            "entidades":
            Entidades,

            "respuesta":
            RespuestaGenerada

        }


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

                "status":
                "error",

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

@app.route(
            "/vision",
            methods = ["POST"]
          )

def a3_Vision():


    RutaTemporal = None


    try:


        if "imagen" not in request.files:


            return jsonify(

                {

                    "status":
                    "error",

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

                    "status":
                    "error",

                    "mensaje":
                    "No se seleccionó una imagen."

                }

            ), 400


        RutaTemporal = (

            a0_GuardarImagenTemporal(

                Archivo

            )

        )


        ResultadoVisual = (

            ModuloVisual

            .a8_ClasificarImagenConDetalles(

                RutaTemporal

            )

        )


        ClaseDetectada = (

            ResultadoVisual.get(

                "clase"

            )

        )


        Confianza = (

            ResultadoVisual.get(

                "confianza",

                0.0

            )

        )


        RespuestaGenerada = (

            f"El producto fue clasificado como "

            f"{ClaseDetectada} "

            f"con una confianza de "

            f"{Confianza * 100:.2f}%."

        )


        Resultado = {

            "status":
            "ok",

            "tipo":
            "visual",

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


    except Exception as Error:


        app.logger.exception(

            "Error al procesar el endpoint /vision."

        )


        return jsonify(

            {

                "status":
                "error",

                "tipo_error":
                type(Error).__name__,

                "mensaje":
                str(Error)

            }

        ), 500


    finally:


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

# El agente acepta:
#
# - Solo texto.
# - Solo imagen.
# - Texto e imagen.
#
# El texto se recibe mediante request.form.
# La imagen se recibe mediante request.files.

@app.route(
            "/agent",
            methods = ["POST"]
          )

def a4_Agente():


    RutaTemporal = None


    try:


        ########################################################################
        ## Recepción de datos
        ########################################################################
        ##;

        Consulta = request.form.get(

            "consulta",

            ""

        )


        Consulta = Consulta.strip()


        Archivo = request.files.get(

            "imagen"

        )


        TieneImagen = (

            Archivo is not None

            and

            bool(

                Archivo.filename

            )

        )


        ########################################################################
        ## Validación
        ########################################################################
        ##;

        if (

            not Consulta

            and

            not TieneImagen

        ):


            return jsonify(

                {

                    "status":
                    "error",

                    "mensaje":
                    "Debes introducir una consulta, "
                    "una imagen o ambas."

                }

            ), 400


        ########################################################################
        ## Variables NLP
        ########################################################################
        ##;

        Intencion = None

        Entidades = {}

        RespuestaTexto = None


        ########################################################################
        ## Procesamiento NLP
        ########################################################################
        ##;

        if Consulta:


            (

                Intencion,

                Entidades,

                RespuestaTexto

            ) = a0_ProcesarTexto(

                Consulta

            )


        ########################################################################
        ## Procesamiento visual
        ########################################################################
        ##;

        ResultadoVisual = None


        if TieneImagen:


            RutaTemporal = (

                a0_GuardarImagenTemporal(

                    Archivo

                )

            )


            ResultadoVisual = (

                ModuloVisual

                .a8_ClasificarImagenConDetalles(

                    RutaTemporal

                )

            )


        ########################################################################
        ## Generación de respuesta
        ########################################################################
        ##;

        if (

            Consulta

            and

            ResultadoVisual is not None

        ):


            ClaseDetectada = (

                ResultadoVisual.get(

                    "clase"

                )

            )


            Confianza = (

                ResultadoVisual.get(

                    "confianza",

                    0.0

                )

            )


            RespuestaFinal = (

                f"{RespuestaTexto} "

                f"El análisis visual clasificó "

                f"el producto como "

                f"{ClaseDetectada} "

                f"con una confianza de "

                f"{Confianza * 100:.2f}%."

            )


            TipoSolicitud = (

                "texto_imagen"

            )


        elif Consulta:


            RespuestaFinal = (

                RespuestaTexto

            )


            TipoSolicitud = (

                "texto"

            )


        else:


            ClaseDetectada = (

                ResultadoVisual.get(

                    "clase"

                )

            )


            Confianza = (

                ResultadoVisual.get(

                    "confianza",

                    0.0

                )

            )


            RespuestaFinal = (

                f"El producto fue clasificado como "

                f"{ClaseDetectada} "

                f"con una confianza de "

                f"{Confianza * 100:.2f}%."

            )


            TipoSolicitud = (

                "imagen"

            )


        ########################################################################
        ## Resultado final
        ########################################################################
        ##;

        Resultado = {

            "status":
            "ok",

            "tipo":
            TipoSolicitud,

            "consulta":
            Consulta if Consulta else None,

            "intencion":
            Intencion,

            "entidades":
            Entidades,

            "resultado_visual":
            ResultadoVisual,

            "respuesta":
            RespuestaFinal

        }


        ########################################################################
        ## Historial
        ########################################################################
        ##;

        Historial.a1_GuardarHistorial(

            Consulta = (

                Consulta

                if Consulta

                else None

            ),

            Intencion = Intencion,

            Entidades = Entidades,

            Respuesta = RespuestaFinal,

            Imagen = (

                Archivo.filename

                if TieneImagen

                else None

            ),

            ResultadoVisual = (

                ResultadoVisual.get(

                    "clase"

                )

                if ResultadoVisual is not None

                else None

            )

        )


        ########################################################################
        ## Respuesta HTTP
        ########################################################################
        ##;

        return jsonify(

            Resultado

        ), 200


    except Exception as Error:


        app.logger.exception(

            "Error al procesar el endpoint /agent."

        )


        return jsonify(

            {

                "status":
                "error",

                "tipo_error":
                type(Error).__name__,

                "mensaje":
                str(Error)

            }

        ), 500


    finally:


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

            "status":
            "error",

            "mensaje":
            "La imagen supera el límite permitido de 10 MB."

        }

    ), 413


################################################################################
## INICIO DEL SERVIDOR
################################################################################
##;

if __name__ == "__main__":


    app.run(

        host = "0.0.0.0",

        port = 5000,

        debug = False

    )
