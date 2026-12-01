# Nombre: Oscar Alejandro Hernández Rodríguez
# Matrícula: 07304488

# Avance de proyecto 1 - BakeOps AI

# Fecha: 19-10-2026

################################################################################
## Módulo de conocimiento de BakeOps AI
################################################################################
#;
# En este módulo se almacena toda la información que el chatbot utiliza para
# interactuar con el usuario.
# Incluye lo que son intenciones, entidades, datos de la panadería en general
# como recetas, parámetros de calidad, producción, responsables.

class m_BaseConocimiento:

  def __init__(self):

    # Base de conocimientos
    # La técnica que se utilizará por simplicidad será un diccionario.
    self.Base = {

      # Almacenamiento de intenciones reconocidas
      # por el chatbot, junto con palabras clave y respuestas asociadas.

      "intenciones": {

        "saludo": {
          "palabras_clave": ["hola", "buenas", "buenos dias"],
          "respuesta": "Hola, soy BakeOps AI. ¿En qué te puedo ayudar?"
        },

        "consulta_inventario": {
          "palabras_clave": ["inventario", "existencias", "almacen"],
          "respuesta": "Actualmente existe inventario suficiente de materias primas para la producción programada."
        },

        "produccion_programada": {
          "palabras_clave": ["producira", "produccion", "hoy"],
          "respuesta": "Hoy está programada la producción de pan francés, bolillos y conchas."
        },

        "cantidad_produccion": {
          "palabras_clave": ["cuantas", "piezas"],
          "respuesta": "La producción programada para hoy es de 1275 piezas."
        },

        "consulta_receta": {
          "palabras_clave": ["receta"],
          "respuesta": "La receta del pan frances lleva harina, agua, levadura y sal."
        },

        "horario_produccion": {
          "palabras_clave": ["hora", "horario"],
          "respuesta": "La producción de L-V inicia a las 6:00 a.m."
        },

        "consulta_productos": {
          "palabras_clave": ["productos"],
          "respuesta": "La empresa fabrica pan frances, bolillos, conchas, donas y pan integral."
        },

        "estado_orden": {
          "palabras_clave": ["orden", "estado"],
          "respuesta": "La orden de producción actual se encuentra en marcha."
        },

        "consulta_responsable": {
          "palabras_clave": ["supervisor","encargado","responsable"],
          "respuesta": "El supervisor del turno actual es Ricardo Monsiváis."
        },

        "procedimiento_fabricacion": {
          "palabras_clave": ["proceso", "fabricacion"],
          "respuesta": "El proceso incluye mezcla, amasado, fermentación, horneado y empaque."
        },

        "criterios_calidad": {
          "palabras_clave": ["calidad"],
          "respuesta": "Los productos deben cumplir con las especificaciones de calidad establecidas."
        },

        "ayuda": {
          "palabras_clave": ["ayuda"],
          "respuesta": "Puedo ayudarte con inventarios, producción, recetas, calidad y órdenes de producción."
        }

      },
      # Aqui se almacenan las entidades, entre ellos están productos,
      # ingredientes, procesos, áreas de la panadería.
      "entidades": {

        "productos": [
          "pan frances",
          "bolillo",
          "concha",
          "dona",
          "pan integral"
        ],

        "ingredientes": [
          "harina",
          "agua",
          "levadura",
          "sal",
          "azúcar",
          "mantequilla",
          "huevo",
          "leche"
        ],

        "areas": [
          "inventario",
          "almacen",
          "produccion",
          "calidad",
          "empaque"
        ],

        "roles": [
          "supervisor",
          "operador",
          "gerente",
          "inspector"
        ],

        "procesos": [
          "mezclado",
          "amasado",
          "fermentacion",
          "horneado",
          "enfriamiento",
          "empaque"
        ],

        "unidades": [
          "kg",
          "kilogramos",
          "g",
          "gramos",
          "litros",
          "ml",
          "piezas",
          "unidades"
        ],

        "tiempo": [
          "hoy",
          "mañana",
          "ayer",
          "turno",
          "horario"
        ],

        "documentos": [
          "receta",
          "orden",
          "orden de produccion"
        ]

      },
      # Tenemos la base de recetas por producto

      "recetas": {

        "pan frances":
            "La receta del pan frances lleva harina, agua, levadura y sal.",

        "bolillo":
            "La receta del bolillo lleva harina, agua, levadura y sal.",

        "concha":
           "La receta de la concha lleva harina, azúcar, mantequilla y levadura.",

       "dona":
           "La receta de la dona lleva harina, azúcar, huevo y leche.",

        "pan integral":
           "La receta del pan integral lleva harina integral, agua y levadura."
      },

      # Información referente a los inventarios.
      "inventarios": {

        "harina":
          "Hay 500 kg de harina en inventario.",

        "agua":
          "Hay suficiente agua para la producción.",

        "levadura":
          "Hay 30 kg de levadura en inventario.",

        "azúcar":
          "Hay 80 kg de azúcar en inventario."
      },
      # Datos para la programación de la producción.
      "produccion": {

        "pan frances":
          "El pan frances está programado para producción hoy.",

        "concha":
          "La concha está programada para producción mañana.",

        "bolillo":
          "El bolillo está programado para producción la semana entrante.",

        "dona":
          "La dona está programada para producción hoy.",

        "pan integral":
          "El pan integral está programado para producción mañana."
      },
      # Parámetros de calidad también los almacenamos en esta base de conocimientos.
      "calidad": {

        "pan frances":
            "Debe presentar color dorado uniforme.",

        "concha":
            "Debe conservar su cubierta azucarada.",

        "dona":
            "Debe presentar tamaño uniforme.",

        "bolillo":
            "Debe permanecer en reposo el tiempo máximo de receta.",

        "pan integral":
            "Conservar en cámara de atemperado el doble de tiempo."
      },
      # Concentración de los detalles de algunos procesos
      # que forman parte de la producción, comunes en algunos productos.
      "detalle_procesos": {

        "mezclado":
            "En mezclado se integran los ingredientes.",

        "amasado":
            "En amasado se desarrolla la masa.",

        "fermentacion":
            "En fermentación la masa incrementa su volumen.",

        "horneado":
            "En horneado se cuece el producto."
      },
      # Supervisores de cada área
      "supervisores": {

        "produccion":
            "Ricardo Monsiváis supervisa producción.",

        "calidad":
            "María Jimenez supervisa calidad.",

        "empaque":
            "Juan Martinez supervisa empaque."
      }
      # La estructura que definimos anteriormente
      # puede continuar extendiéndose para nuevas entidades, intenciones
      # o fuentes de conocimiento, según se requiera.

    }

  # La siguiente función se implemetó para que los demás módulos
  # puedan acceder a la base de conocimientos.
  def a3_ObtenerBase(self):

    return self.Base

