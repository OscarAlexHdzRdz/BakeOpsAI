# Nombre: Oscar Alejandro Hernández Rodríguez
# Matrícula: 07304488

# Avance de proyecto 2 - BakeOps AI

# Fecha: 11-11-2026
#
# IMPORTS
from datetime import datetime

################################################################################
## Módulo de historial
################################################################################
##;

# Este módulo es para guardar las interacciones realizadas
# durante la ejecución del sistema. Se registran tanto las
# consultas de texto como de imágenes.

class m_Historial:

  def __init__(self):

    # Por practicidad el historial se almacena en una lista.
    self.Historial = []

  def a1_GuardarHistorial(
                          self,
                          Consulta,
                          Intencion,
                          Entidades,
                          Respuesta,
                          Imagen = None,
                          ResultadoVisual = None,
                          TiempoRespuesta = 0
                         ):

    # Se crea un registro con toda la información
    # generada durante una interacción.

    Registro = {
      # Fecha y hora de la interacción.
      "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),

      # Consulta de texto realizada por el usuario.
      "consulta": Consulta,

      # Intención identificada por el clasificador.
      "intencion": Intencion,

      # Entidades encontradas dentro de la consulta.
      "entidades": Entidades,

      # Ruta de imagen cuando la interacción
      # corresponde al módulo visual.
      "imagen": Imagen,

      # Resultado generado por el clasificador visual.
      "resultado_visual": ResultadoVisual,

      # Respuesta generada por el asistente.
      "respuesta": Respuesta

    }

    # El registro se agrega al historial general
    # de conversaciones del sistema.
    self.Historial.append(Registro)

  def a2_ObtenerHistorial(self):

    # Esta función regresa todo el historial
    # almacenado hasta el momento.
    return self.Historial
