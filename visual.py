# Nombre: Oscar Alejandro Hernández Rodríguez
# Matrícula: 07304488

# Avance de proyecto 2 - BakeOps AI

# Fecha: 11-11-2026

#
# IMPORTS
import numpy as np
import tensorflow as tf

from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix

from tensorflow.keras.applications import ResNet50
from tensorflow.keras.applications.resnet50 import preprocess_input

################################################################################
## Módulo visual
################################################################################
##;

# Este módulo es responsable de clasificar imágenes
# relacionadas con el control de calidad de productos
# panaderos utilizando ResNet50.

class m_Visual:

  def __init__(self,RutaDataset):

    # Ruta donde se encuentran las imágenes organizadas
    # por categorías.
    self.RutaDataset = RutaDataset

  def a1_CargarDataset(self):

    # Se cargan las imágenes desde las carpetas
    # definidas para cada categoría.
    Dataset = tf.keras.utils.image_dataset_from_directory(

                                                        self.RutaDataset,
                                                        validation_split = 0.20,
                                                        subset = "both",
                                                        seed = 42,
                                                        image_size = (224,224),
                                                        batch_size = 32
                                                        )

    # Se almacena el conjunto de entrenamiento.
    self.TrainDataset = Dataset[0]

    # Se almacena el conjunto de prueba.
    self.TestDataset = Dataset[1]

    # Se guardan los nombres de las categorías.
    self.Clases = self.TrainDataset.class_names

  def a2_PrepararImagenes(self):

    # Se preparan las imágenes de entrenamiento para
    # que puedan ser utilizadas por ResNet50.
    self.TrainDataset = self.TrainDataset.map(
                                              lambda x,y:
                                              (
                                                preprocess_input(x),
                                                y
                                              )
                                             )

    # Se preparan las imágenes de prueba utilizando
    # el mismo procedimiento.
    self.TestDataset = self.TestDataset.map(
                                            lambda x,y:
                                            (
                                              preprocess_input(x),
                                              y
                                            )
                                           )

  def a3_CrearModelo(self):

    # Se carga el modelo ResNet50 previamente
    # entrenado con ImageNet.
    BaseModel = ResNet50(
      weights = "imagenet",
      include_top = False,
      input_shape = (224,224,3)
    )

    # Se congelan las capas previamente entrenadas.
    BaseModel.trainable = False

    # Capa de entrada del modelo.
    Entradas = tf.keras.Input(

      shape = (224,224,3)

    )

    # Las imágenes se envían a ResNet50.
    x = BaseModel(
      Entradas,
      training = False
    )

    # Reduce la salida generada por ResNet50.
    x = tf.keras.layers.GlobalAveragePooling2D()(x)

    # Se utiliza Dropout para reducir sobreajuste.
    x = tf.keras.layers.Dropout(0.30)(x)

    # Capa de salida para generar categoría final.
    Salidas = tf.keras.layers.Dense(
      len(self.Clases),
      activation = "softmax"
    )(x)

    # Construcción del modelo final.
    self.Modelo = tf.keras.Model(
      Entradas,
      Salidas
    )

    # Configuración del entrenamiento.
    self.Modelo.compile(
      optimizer = "adam",
      loss = "sparse_categorical_crossentropy",
      metrics = ["accuracy"]
    )

  def a4_EntrenarModelo(self):

    # Entrenamiento del clasificador visual.
    self.History = self.Modelo.fit(
      self.TrainDataset,
      validation_data = self.TestDataset,
      epochs = 10
    )

  def a5_EvaluarModelo(self):

    # Listas para almacenar valores reales
    # y predicciones generadas.
    y_real = []

    y_pred = []

    # Se recorren imágenes de prueba.
    for Imagenes,Leyendas in self.TestDataset:

      # Se generan predicciones.
      Predicciones = self.Modelo.predict(
        Imagenes,
        verbose = 0
      )

      # Se almacenan clases reales.
      y_real.extend(
        Leyendas.numpy()
      )

      # Se almacenan clases predichas.
      y_pred.extend(
        np.argmax(
          Predicciones,
          axis = 1
        )
      )

    print("*******************************************************")
    print("Accuracy")
    print("*******************************************************")

    # Cálculo de exactitud del modelo.
    Accuracy = accuracy_score(
      y_real,
      y_pred
    )

    print(Accuracy)

    print("*******************************************************")
    print("Reporte de clasificación")
    print("*******************************************************")

    # Se muestran métricas de clasificación
    # para cada categoría.
    print(
      classification_report(
        y_real,
        y_pred,
        target_names = self.Clases
      )
    )

    print("*******************************************************")
    print("Matriz de confusión")
    print("*******************************************************")

    # Se muestran aciertos y errores de clasificación.
    print(
      confusion_matrix(
        y_real,
        y_pred
      )
    )

  def a6_EntrenarClasificadorVisual(self):

    # Ejecución completa del flujo de entrenamiento.
    self.a1_CargarDataset()
    self.a2_PrepararImagenes()
    self.a3_CrearModelo()
    self.a4_EntrenarModelo()
    self.a8_GuardarModelo()
    self.a9_CargarModelo()

  def a7_ClasificarImagen(self,RutaImagen):

    # Se carga la imagen que desea analizar el usuario.
    Imagen = tf.keras.utils.load_img(
      RutaImagen,
      target_size = (224,224)
    )

    # Conversión de imagen a arreglo numérico.
    Imagen = tf.keras.utils.img_to_array(
      Imagen
    )

    # Preparación de la imagen para ResNet50.
    Imagen = preprocess_input(
      Imagen
    )

    # Se agrega una dimensión adicional para
    # permitir la clasificación.
    Imagen = np.expand_dims(
      Imagen,
      axis = 0
    )

    # Se obtiene la predicción del modelo.
    Prediccion = self.Modelo.predict(
      Imagen,
      verbose = 0
    )

    # Se identifica la posición de la clase
    # con mayor probabilidad.
    IndiceClase = np.argmax(
      Prediccion
    )

    # Obtención del nombre de la clase detectada.
    ClaseDetectada = self.Clases[
      IndiceClase
    ]

    return ClaseDetectada

  def a8_GuardarModelo(self):

    # Guarda el modelo visual entrenado para
    # reutilizarlo posteriormente sin necesidad
    # de volver a entrenar.

    self.Modelo.save(
      "modelo_visual.keras"
    )

    print(
      "Modelo visual guardado en: modelo_visual.keras"
    )

  def a9_CargarModelo(self):

    # Carga un modelo previamente entrenado
    # desde el archivo almacenado en disco.

    self.Modelo = tf.keras.models.load_model(
      "modelo_visual.keras"
    )

    print(
      "Modelo visual cargado desde: modelo_visual.keras"
    )
