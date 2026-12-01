# Nombre: Oscar Alejandro Hernández Rodríguez
# Matrícula: 07304488

# Avance de proyecto 2 - BakeOps AI

# Fecha: 11-11-2026

################################################################################
## Módulo de generación de respuestas
################################################################################
##;

# En este módulo se prepara la respuesta al usuario.
# Siguiendo los criterios de intencion + entidad cuando aplique.
# Ahora hay un componente de texto y uno de imagen.

class m_GeneraRespuesta:

  def __init__(self, BaseConocimientos):

    # Se guarda la base de conocimientos de BakeOps
    # para consultar la información necesaria al
    # momento de generar respuestas.
    self.BaseConocimientos = BaseConocimientos

  def a2_GenerarRespuestaHibrida(self,RespuestaTexto,ResultadoVisual):

        return (f"{RespuestaTexto}\n\n"
                f"Resultado visual: {ResultadoVisual}")

  def a1_GenerarRespuesta(
                          self,
                          Intencion,
                          Entidades,
                          ResultadoVisual = None
                          ):

    # Si existe un resultado proveniente del módulo visual,
    # se genera una respuesta relacionada con la clasificación
    # obtenida por ResNet50.

    if ResultadoVisual:

      if ResultadoVisual == "Normal":

        RespuestaTexto = (
            "La imagen analizada corresponde a un producto "
            "que cumple con las especificaciones de calidad."
        )

        return self.a2_GenerarRespuestaHibrida(
                    RespuestaTexto,
                    ResultadoVisual
                )

      if ResultadoVisual == "Subhorneado":

        RespuestaTexto = (
            "La imagen analizada muestra evidencia de una "
            "cocción insuficiente del producto."
        )

        return self.a2_GenerarRespuestaHibrida(
                    RespuestaTexto,
                    ResultadoVisual
                )
      if ResultadoVisual == "Sobrehorneado":

        RespuestaTexto = (
            "La imagen analizada presenta evidencia de "
            "sobrehorneado o exceso de cocción."
        )

        return self.a2_GenerarRespuestaHibrida(
                    RespuestaTexto,
                    ResultadoVisual
                )

      if ResultadoVisual == "Deforme":

        RespuestaTexto = (
            "La imagen analizada presenta deformaciones "
            "respecto a las especificaciones definidas."
        )

        return self.a2_GenerarRespuestaHibrida(
                    RespuestaTexto,
                    ResultadoVisual
                )
    # Si la intención corresponde a una consulta de receta,
    # se intenta localizar el producto solicitado.

    if Intencion == "consulta_receta":

      Producto = Entidades.get("productos")

      if Producto:

        return self.BaseConocimientos["recetas"].get(
            Producto,
            "No encontré la receta solicitada."
        )

    # Se consulta información relacionada con inventarios.

    if Intencion == "consulta_inventario":

      Ingrediente = Entidades.get("ingredientes")

      if Ingrediente:

        return self.BaseConocimientos["inventarios"].get(
            Ingrediente,
            "No encontré información de inventario."
        )

    # Se consulta la producción programada para un producto.

    if Intencion == "produccion_programada":

      Producto = Entidades.get("productos")

      if Producto:

        return self.BaseConocimientos["produccion"].get(
            Producto,
            "No encontré información de producción."
        )

    # Se consultan los criterios de calidad asociados
    # a un producto.

    if Intencion == "criterios_calidad":

      Producto = Entidades.get("productos")

      if Producto:

        return self.BaseConocimientos["calidad"].get(
            Producto,
            "No encontré criterios de calidad."
        )

    # Se consulta el procedimiento de fabricación.

    if Intencion == "procedimiento_fabricacion":

      Proceso = Entidades.get("procesos")

      if Proceso:

        return self.BaseConocimientos["detalle_procesos"].get(
            Proceso,
            "No encontré información del proceso."
        )

    # Se consulta el supervisor asociado a un área.

    if Intencion == "supervisor_produccion":

      Area = Entidades.get("areas")

      if Area:

        return self.BaseConocimientos["supervisores"].get(
            Area,
            "No encontré supervisor para esa área."
        )

    # Si la intención detectada tiene una respuesta general
    # definida en la base de conocimientos se utiliza dicha
    # respuesta.

    if Intencion in self.BaseConocimientos["intenciones"]:

      return self.BaseConocimientos["intenciones"][Intencion]["respuesta"]

    # Si no fue posible identificar la consulta se devuelve
    # una respuesta genérica.
    return ("Lo siento, no entendí tu consulta.Intenta nuevamente.")
