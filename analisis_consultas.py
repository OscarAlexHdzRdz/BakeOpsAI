# Nombre: Oscar Alejandro Hernández Rodríguez
# Matrícula: 07304488

# Avance de proyecto 2 - BakeOps AI

# Fecha: 11-11-2026

#
# IMPORTS
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix

################################################################################
## Módulo de análisis de consultas
################################################################################
##;

# Aquí vamos a detectar la intención del usuario, será a de mayor puntaje.

class m_AnalizarConsultas:

  def __init__(self,BaseConocimientos, DatosEntrenamiento):
    # Se guarda la base de conocimientos de BakeOps
    # para aquí consultar las intenciones y palabras claves
    self.BaseConocimientos = BaseConocimientos

    # Dataset para entrenamiento
    self.DatosEntrenamiento = DatosEntrenamiento

    # Representación TF-IDF
    self.Vectorizador = TfidfVectorizer()

    # Clasificador Naive Bayes
    self.Modelo = MultinomialNB()

  def a1_PrepararDataset(self):

    Textos = []        # Hacemos lista para almacenar consultas
    Intenciones = []   # Hacemos lista para almacenar intenciones

    # Aquí vamos a iterar en la base de conocimientos, recorriendo
    # cada intención. Este módulo especificamente busca en las intenciones.
    for ConsultaProcesada,Intencion in self.DatosEntrenamiento:

      # Consulta procesada
      # Se une la consulta para formar la cadena de texo
      TextoProcesado = " ".join(ConsultaProcesada)
      Textos.append(TextoProcesado)   # Se almacena el texto
      Intenciones.append(Intencion)   # Se almacena la intención que le corresponde

    return Textos, Intenciones

  def a2_DividirDataset(self):
      # En este punto ya tenemos textos con etiquetas
      Textos, Intenciones = self.a1_PrepararDataset()

      #Dividimos dataset en entrenamiento y prueba
      self.X_train,self.X_test,self.y_train,self.y_test = train_test_split(Textos,
                                                                           Intenciones,
                                                                           test_size = 0.20,
                                                                           random_state = 42,
                                                                           stratify = Intenciones)

  def a3_VectorizarTFIDF(self):
      # Vocabulario solo con datos de entrenamiento
      self.X_train_vectorizado = self.Vectorizador.fit_transform(self.X_train)
      # Conjunto de pruebas utiliza el vocabulario aprendido en la linea anterior
      self.X_test_vectorizado =  self.Vectorizador.transform(self.X_test)

  def a4_EntrenarClasificador(self):
      # Entrenamiento del modelo Naive Bayes
      self.Modelo.fit(self.X_train_vectorizado,self.y_train)

  def a5_EvaluarClasificador(self):
      # Generación de predicciones del conjunto de prueba
      y_pred = self.Modelo.predict(self.X_test_vectorizado)

      print("*******************************************************")
      print("Reporte de clasificación")
      print("*******************************************************")
      # Aquí obtenemos precisión, recall y F1-score para cada intención
      print(classification_report(self.y_test,y_pred))

      print("*******************************************************")
      print("Matriz de confusión")
      print("*******************************************************")
      # Matriz de confusión (aciertos y errores)
      print(confusion_matrix(self.y_test,y_pred))


  def a6_EntrenarModelo(self):
      # Ejecució completa del proceso de entrenamiento
      # Esto nos muestra claramente el orden de la arquitectura del modulo
      self.a2_DividirDataset() # Division dataset
      self.a3_VectorizarTFIDF() # Vectorización TF-IDF
      self.a4_EntrenarClasificador() # Entrenamiento del clasificador

  def a7_GuardarModelo(self):

      joblib.dump(self.Modelo,"modelo_intenciones.pkl")

      joblib.dump(self.Vectorizador,"vectorizador.pkl")

      print("Modelo guardado en: modelo_intenciones.pkl")
      print("Vectorizador guardado en: vectorizador.pkl")

  def a8_AnalizarConsulta(self, ConsultaProcesada):

      # La consulta ya viene procesada desde el
      # módulo de procesamiento de texto

      TextoProcesado = " ".join(ConsultaProcesada)

      # Transformación de consulta a TD-IDF
      VectorConsulta = self.Vectorizador.transform([TextoProcesado])

      # Intención más probable
      Intencion = self.Modelo.predict(VectorConsulta)[0]

      return Intencion

