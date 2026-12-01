# Nombre: Oscar Alejandro Hernández Rodríguez
# Matrícula: 07304488

# Avance de proyecto 1 - BakeOps AI

# Fecha: 20-10-2026

################################################################################
## Módulo de identificación de entidades
################################################################################
##;
class m_IdentificarEntidades:

  def __init__(self, BaseConocimientos):

    # Se guarda la base de conocimientos de BakeOps
    # para aquí consultar las entidades que ahí se registran.
    self.BaseConocimientos = BaseConocimientos

  def a1_IdentificarEntidades(self, ConsultaProcesada):

      Entidades ={} # Inicializamos una lista para guardar las entidades que se
                    # encuentren

      ConsultaTexto = " ".join(ConsultaProcesada)

      for Categoria, ListaEntidades in self.BaseConocimientos["entidades"].items():
        # Vamos a recorrer cada categoría que se tenga registrada en la
        # Base de conocimientos

        for Entidad in ListaEntidades:

          # Verificamos si la entidad aparece en la consulta.
          if Entidad in ConsultaTexto:

            # Si existe coincidencia se guarda junto con la categoría
            Entidades[Categoria] = Entidad

      # Regresamos todas las entidades identificadas, para los módulos siguientes
      return Entidades
