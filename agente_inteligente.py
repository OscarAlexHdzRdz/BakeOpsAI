# Nombre: Oscar Alejandro Hernández Rodríguez
# Matrícula: 07304488

# Proyecto Final - BakeOps AI

# Fecha: XX-XX-2026

################################################################################
## Módulo de agente inteligente
################################################################################
##;

# Este módulo implementa el agente inteligente de BakeOps AI.
# Su función es coordinar los diferentes componentes de la solución:
#
# - Procesamiento de lenguaje natural
# - Clasificador de intenciones
# - Identificación de entidades
# - Generación de respuestas
# - Clasificador visual
#
# El agente implementa una arquitectura híbrida:
#
# Componente reactivo:
# Toma decisiones inmediatas dependiendo de los datos recibidos.
#
# Componente deliberativo:
# Decide qué herramienta o módulo utilizar para resolver la solicitud.

class m_AgenteInteligente:

  def __init__(
                self,
                Procesador,
                Analizador,
                Identificador,
                Generador,
                ModuloVisual
              ):

    # Se almacenan referencias a todos los componentes
    # que forman parte de la arquitectura de BakeOps AI.

    self.Procesador = Procesador

    self.Analizador = Analizador

    self.Identificador = Identificador

    self.Generador = Generador

    self.ModuloVisual = ModuloVisual


  def a1_ProcesarTexto(
                        self,
                        Consulta
                      ):

    #*******************************************************
    # Procesamiento NLP
    #*******************************************************

    ConsultaProcesada = (
        self.Procesador.a1_ProcesarConsulta(
            Consulta
        )
    )

    #*******************************************************
    # Clasificación de intención
    #*******************************************************

    Intencion = (
        self.Analizador.a8_AnalizarConsulta(
            ConsultaProcesada
        )
    )

    #*******************************************************
    # Identificación de entidades
    #*******************************************************

    Entidades = (
        self.Identificador.a1_IdentificarEntidades(
            ConsultaProcesada
        )
    )

    #*******************************************************
    # Generación de respuesta
    #*******************************************************

    Respuesta = (
        self.Generador.a1_GenerarRespuesta(
            Intencion,
            Entidades
        )
    )

    return {

      "tipo": "texto",

      "intencion": Intencion,

      "entidades": Entidades,

      "respuesta": Respuesta

    }


  def a2_ProcesarImagen(
                         self,
                         RutaImagen
                       ):

    #*******************************************************
    # Clasificación visual
    #*******************************************************

    ResultadoVisual = (
        self.ModuloVisual.a7_ClasificarImagen(
            RutaImagen
        )
    )

    #*******************************************************
    # Generación de respuesta visual
    #*******************************************************

    Respuesta = (
        self.Generador.a1_GenerarRespuesta(
            Intencion = None,
            Entidades = {},
            ResultadoVisual = ResultadoVisual
        )
    )

    return {

      "tipo": "imagen",

      "resultado_visual": ResultadoVisual,

      "respuesta": Respuesta

    }


  def a3_ProcesarSolicitud(
                            self,
                            Consulta = None,
                            RutaImagen = None
                          ):

    #*******************************************************
    # Decisión del agente inteligente
    #*******************************************************

    # Caso 1
    # Se recibe texto e imagen

    if Consulta and RutaImagen:

      ResultadoTexto = (
          self.a1_ProcesarTexto(
              Consulta
          )
      )

      ResultadoVisual = (
          self.ModuloVisual.a7_ClasificarImagen(
              RutaImagen
          )
      )

      RespuestaFinal = (
          ResultadoTexto["respuesta"]
          +
          "\n\nResultado de inspección visual: "
          +
          ResultadoVisual
      )

      return {

          "tipo": "hibrido",

          "intencion":
          ResultadoTexto["intencion"],

          "entidades":
          ResultadoTexto["entidades"],

          "resultado_visual":
          ResultadoVisual,

          "respuesta":
          RespuestaFinal

      }


    # Caso 2
    # Solo imagen

    if RutaImagen:

      return (
          self.a2_ProcesarImagen(
              RutaImagen
          )
      )


    # Caso 3
    # Solo texto

    if Consulta:

      return (
          self.a1_ProcesarTexto(
              Consulta
          )
      )


    # Caso 4
    # No se recibió información

    return {

        "tipo": "error",

        "respuesta":
        "No se recibió una consulta o imagen para analizar."

    }
