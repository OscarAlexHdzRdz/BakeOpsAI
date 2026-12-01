# Nombre: Oscar Alejandro Hernández Rodríguez
# Matrícula: 07304488

# Avance de proyecto 2 - BakeOps AI

# Fecha: 11-11-2026

################################################################################
## Módulo de evaluación del chatbot
################################################################################
##;

class m_Evaluacion:

  def __init__(
      self,
      Historial,
      Analizador,
      ModuloVisual
  ):

    # Referencia al historial de conversaciones
    self.Historial = Historial

    # Referencia al clasificador de intenciones
    self.Analizador = Analizador

    # Referencia al clasificador visual
    self.ModuloVisual = ModuloVisual

  def a1_EvaluarChatbot(self):

    print("\n*******************************************************")
    print("Evaluación del clasificador textual")
    print("*******************************************************")

    self.Analizador.a5_EvaluarClasificador()

    # Evaluación del clasificador visual

    print("\n*******************************************************")
    print("Evaluación del clasificador visual")
    print("*******************************************************")

    self.ModuloVisual.a5_EvaluarModelo()

    # Evaluación conversacional

    print("\n*******************************************************")
    print("Evaluación conversacional")
    print("*******************************************************")

    Registros = self.Historial.a2_ObtenerHistorial()

    TotalConsultas = len(Registros)
    Desconocidas = 0
    ConsultasTexto = 0
    ConsultasImagen = 0
    TiempoTotalRespuesta = 0

    # Se recorren todos los registros almacenados
    for Registro in Registros:

      if Registro.get("consulta") is not None:

        ConsultasTexto += 1

      if Registro.get("imagen") is not None:

        ConsultasImagen += 1

      if Registro.get("intencion") == "desconocida":

        Desconocidas += 1

      if "tiempo_respuesta" in Registro:

        TiempoTotalRespuesta += Registro[
          "tiempo_respuesta"
      ]

    Reconocidas = TotalConsultas - Desconocidas

    if TotalConsultas > 0:

      PrecisionConversacional = (Reconocidas / TotalConsultas) * 100

      Fallback = (Desconocidas / TotalConsultas) * 100

      TiempoPromedio = (TiempoTotalRespuesta / TotalConsultas)

    else:

      PrecisionConversacional = 0
      Fallback = 0
      TiempoPromedio = 0

    print("Consultas totales:", TotalConsultas)

    print("Consultas de texto:", ConsultasTexto)

    print("Consultas con imagen:", ConsultasImagen)

    print("Consultas reconocidas:", Reconocidas)

    print("Consultas no reconocidas:", Desconocidas)

    print(
        "Precisión conversacional:",
        round(
            PrecisionConversacional,
            2
        ),
        "%"
    )

    print(
        "Tasa de fallback:",
        round(
            Fallback,
            2
        ),
        "%"
    )

    print(
    "Tiempo promedio respuesta:",
    round(
        TiempoPromedio,
        2
    ),
    "segundos"
    )
