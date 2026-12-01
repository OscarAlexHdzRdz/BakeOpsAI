
# Nombre: Oscar Alejandro Hernández Rodríguez
# Matrícula: 07304488

# Proyecto Final - BakeOps AI

# Fecha: XX-XX-2026


################################################################################
## IMPORTS
################################################################################
##;

import os
import numpy as np

from PIL import Image


################################################################################
## IMPORTACIÓN DEL INTÉRPRETE TENSORFLOW LITE
################################################################################
##;

# Primero se intenta utilizar LiteRT.
#
# LiteRT permite ejecutar el modelo .tflite
# sin instalar TensorFlow completo.
#
# Si LiteRT no está disponible, se utiliza
# TensorFlow Lite como respaldo para Colab.

try:

    from ai_edge_litert.interpreter import Interpreter

    RUNTIME_VISUAL = "LiteRT"


except ImportError:

    try:

        import tensorflow as tf

        Interpreter = tf.lite.Interpreter

        RUNTIME_VISUAL = "TensorFlow Lite"


    except ImportError as Error:

        raise ImportError(

            "No se encontró un intérprete compatible "
            "con TensorFlow Lite. Instala ai-edge-litert."

        ) from Error


################################################################################
## Módulo visual
################################################################################
##;

# Este módulo es responsable de clasificar imágenes
# relacionadas con el control de calidad de productos
# panaderos.
#
# El modelo fue entrenado originalmente utilizando
# ResNet50 y posteriormente convertido al formato
# TensorFlow Lite.
#
# La inferencia utiliza:
#
# - modelo_visual.tflite
# - LiteRT
# - Pillow
# - NumPy
#
# Este módulo no requiere cargar TensorFlow completo
# cuando se ejecuta en Render.


class m_Visual:


    def __init__(

        self,

        RutaDataset = None,

        RutaModelo = "modelo_visual.tflite"

    ):


        # Ruta opcional del dataset.
        #
        # Se conserva este atributo para mantener
        # compatibilidad con el diseño original.

        self.RutaDataset = RutaDataset


        # Ruta del modelo TensorFlow Lite.

        self.RutaModelo = RutaModelo


        # Orden exacto utilizado durante
        # el entrenamiento del modelo.

        self.Clases = [

            "Deforme",

            "Normal",

            "Sobrehorneado",

            "Subhorneado"

        ]


        # El intérprete se inicia como None.
        #
        # El modelo se cargará cuando se ejecute
        # a9_CargarModelo o la primera clasificación.

        self.Interpreter = None


        # Información de entrada del modelo.

        self.Entrada = None


        # Información de salida del modelo.

        self.Salida = None


    ############################################################################
    ## Preparación de imagen
    ############################################################################
    ##;


    def a1_PrepararImagen(

        self,

        RutaImagen

    ):


        # Se comprueba que la imagen exista.

        if not os.path.exists(

            RutaImagen

        ):

            raise FileNotFoundError(

                f"No se encontró la imagen: "
                f"{RutaImagen}"

            )


        # Se abre la imagen con Pillow.

        with Image.open(

            RutaImagen

        ) as ImagenOriginal:


            # Se convierte a RGB para asegurar
            # que tenga tres canales.

            Imagen = ImagenOriginal.convert(

                "RGB"

            )


            # Se ajusta al tamaño esperado
            # por el modelo.

            Imagen = Imagen.resize(

                (

                    224,

                    224

                )

            )


            # Se convierte a arreglo NumPy.

            Imagen = np.asarray(

                Imagen,

                dtype = np.float32

            )


        ########################################################################
        ## Preprocesamiento ResNet50
        ########################################################################
        ##;

        # El modelo fue entrenado utilizando:
        #
        # tensorflow.keras.applications.resnet50.preprocess_input
        #
        # Ese preprocesamiento:
        #
        # 1. Cambia RGB a BGR.
        # 2. Resta la media de ImageNet.
        #
        # Se reproduce aquí usando únicamente NumPy.

        Imagen = Imagen[

            ...,

            ::-1

        ]


        Imagen[

            ...,

            0

        ] -= 103.939


        Imagen[

            ...,

            1

        ] -= 116.779


        Imagen[

            ...,

            2

        ] -= 123.680


        # Se agrega una dimensión para obtener:
        #
        # (1,224,224,3)

        Imagen = np.expand_dims(

            Imagen,

            axis = 0

        )


        # Se asegura que el tipo sea float32.

        Imagen = Imagen.astype(

            np.float32

        )


        return Imagen


    ############################################################################
    ## Clasificación de imagen
    ############################################################################
    ##;


    def a7_ClasificarImagen(

        self,

        RutaImagen

    ):


        # El modelo se carga solamente cuando
        # se necesita realizar una clasificación.

        if self.Interpreter is None:

            self.a9_CargarModelo()


        # Se prepara la imagen.

        Imagen = self.a1_PrepararImagen(

            RutaImagen

        )


        # Se coloca la imagen en el tensor
        # de entrada del modelo.

        self.Interpreter.set_tensor(

            self.Entrada["index"],

            Imagen

        )


        # Se ejecuta la inferencia.

        self.Interpreter.invoke()


        # Se obtiene el tensor de salida.

        Prediccion = (

            self.Interpreter.get_tensor(

                self.Salida["index"]

            )

        )


        # Se identifica la posición con
        # la mayor probabilidad.

        IndiceClase = int(

            np.argmax(

                Prediccion[0]

            )

        )


        # Se obtiene el nombre de la clase.

        ClaseDetectada = (

            self.Clases[

                IndiceClase

            ]

        )


        return ClaseDetectada


    ############################################################################
    ## Clasificación con detalles
    ############################################################################
    ##;


    def a8_ClasificarImagenConDetalles(

        self,

        RutaImagen

    ):


        # El modelo se carga solamente cuando
        # sea necesario.

        if self.Interpreter is None:

            self.a9_CargarModelo()


        # Se prepara la imagen.

        Imagen = self.a1_PrepararImagen(

            RutaImagen

        )


        # Se coloca la imagen en la entrada.

        self.Interpreter.set_tensor(

            self.Entrada["index"],

            Imagen

        )


        # Se ejecuta la inferencia.

        self.Interpreter.invoke()


        # Se obtiene la predicción completa.

        Prediccion = (

            self.Interpreter.get_tensor(

                self.Salida["index"]

            )[0]

        )


        # Se identifica la clase con
        # mayor probabilidad.

        IndiceClase = int(

            np.argmax(

                Prediccion

            )

        )


        ClaseDetectada = (

            self.Clases[

                IndiceClase

            ]

        )


        Confianza = float(

            Prediccion[

                IndiceClase

            ]

        )


        # Se crea un diccionario con todas
        # las probabilidades.

        Probabilidades = {}


        for Indice, Clase in enumerate(

            self.Clases

        ):

            Probabilidades[

                Clase

            ] = float(

                Prediccion[

                    Indice

                ]

            )


        return {

            "clase":
            ClaseDetectada,

            "confianza":
            Confianza,

            "probabilidades":
            Probabilidades

        }


    ############################################################################
    ## Carga del modelo TensorFlow Lite
    ############################################################################
    ##;


    def a9_CargarModelo(

        self

    ):


        # Se verifica que el modelo exista.

        if not os.path.exists(

            self.RutaModelo

        ):

            raise FileNotFoundError(

                f"No se encontró el modelo visual: "
                f"{self.RutaModelo}"

            )


        # Se crea el intérprete LiteRT.

        self.Interpreter = Interpreter(

            model_path = self.RutaModelo,

            num_threads = 1

        )


        # Se reserva memoria para los tensores.

        self.Interpreter.allocate_tensors()


        # Se obtiene la información
        # del tensor de entrada.

        self.Entrada = (

            self.Interpreter

            .get_input_details()[0]

        )


        # Se obtiene la información
        # del tensor de salida.

        self.Salida = (

            self.Interpreter

            .get_output_details()[0]

        )


        # Se validan las dimensiones
        # esperadas por el modelo.

        FormaEntrada = tuple(

            self.Entrada["shape"]

        )


        FormaSalida = tuple(

            self.Salida["shape"]

        )


        if FormaEntrada != (

            1,

            224,

            224,

            3

        ):

            raise ValueError(

                f"Forma de entrada inesperada: "
                f"{FormaEntrada}"

            )


        if FormaSalida != (

            1,

            4

        ):

            raise ValueError(

                f"Forma de salida inesperada: "
                f"{FormaSalida}"

            )


        print(

            "Modelo visual cargado desde: "
            "modelo_visual.tflite"

        )


        print(

            "Runtime visual:",

            RUNTIME_VISUAL

        )
