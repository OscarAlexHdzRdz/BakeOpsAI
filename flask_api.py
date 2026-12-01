
# Nombre: Oscar Alejandro Hernández Rodríguez
# Matrícula: 07304488

# Proyecto Final - BakeOps AI

# Fecha: XX-XX-2026


################################################################################
## IMPORTS
################################################################################
##;

from flask import Flask
from flask import request
from flask import jsonify

#from base_conocimiento import m_BaseConocimiento
#from procesamiento import m_ProcesaConsulta
#from analisis_consultas import m_AnalizarConsultas
#from identificacion_entidades import m_IdentificarEntidades
#from generacion_respuestas import m_GeneraRespuesta
#from visual import m_Visual
#from historial import m_Historial
#from agente_inteligente import m_AgenteInteligente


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
# La arquitectura sigue el modelo:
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
## Inicialización de la API
################################################################################
##;

app = Flask(__name__)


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
            "sistema": "BakeOps AI"
        }

    )


################################################################################
## Endpoint chatbot NLP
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

        Datos = request.get_json()

        Consulta = Datos.get(
                              "consulta",
                              ""
                             )

        Resultado = (

            Agente.a3_ProcesarSolicitud(

                Consulta = Consulta

            )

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

        return jsonify(
            Resultado
        )


    except Exception as Error:

        return jsonify(

            {
                "status": "error",
                "mensaje": str(Error)
            }

        ), 500


################################################################################
## Endpoint clasificador visual
################################################################################
##;

# Recibe la ruta de una imagen para realizar
# clasificación visual.

@app.route(
            "/vision",
            methods = ["POST"]
          )

def a3_Vision():

    try:

        Datos = request.get_json()

        RutaImagen = Datos.get(
                                "imagen",
                                ""
                               )

        Resultado = (

            Agente.a3_ProcesarSolicitud(

                RutaImagen = RutaImagen

            )

        )

        Historial.a1_GuardarHistorial(

            Consulta = None,

            Intencion = None,

            Entidades = {},

            Respuesta = Resultado.get(
                                        "respuesta"
                                      ),

            Imagen = RutaImagen,

            ResultadoVisual = Resultado.get(
                                            "resultado_visual"
                                           )

        )

        return jsonify(
            Resultado
        )


    except Exception as Error:

        return jsonify(

            {
                "status": "error",
                "mensaje": str(Error)
            }

        ), 500


################################################################################
## Endpoint agente inteligente
################################################################################
##;

# Este endpoint integra texto e imagen.
# El agente decide qué herramientas utilizar.

@app.route(
            "/agent",
            methods = ["POST"]
          )

def a4_Agente():

    try:

        Datos = request.get_json()

        Consulta = Datos.get(
                              "consulta",
                              None
                             )

        RutaImagen = Datos.get(
                                "imagen",
                                None
                               )

        Resultado = (

            Agente.a3_ProcesarSolicitud(

                Consulta = Consulta,

                RutaImagen = RutaImagen

            )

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
                                      ),

            Imagen = RutaImagen,

            ResultadoVisual = Resultado.get(
                                              "resultado_visual"
                                            )

        )

        return jsonify(
            Resultado
        )


    except Exception as Error:

        return jsonify(

            {
                "status": "error",
                "mensaje": str(Error)
            }

        ), 500


################################################################################
## Inicio del servidor
################################################################################
##;

# Esta sección permite ejecutar la API localmente.

if __name__ == "__main__":

    app.run(

        host = "0.0.0.0",

        port = 5000,

        debug = True

    )
