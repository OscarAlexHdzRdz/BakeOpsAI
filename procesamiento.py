# Nombre: Oscar Alejandro Hernández Rodríguez
# Matrícula: 07304488

# Avance de proyecto 2 - BakeOps AI

# Fecha: 10-11-2026

#
# IMPORTS
import spacy

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

################################################################################
## Módulo de procesamiento de consultas
################################################################################
##;

class m_ProcesaConsulta:

  def __init__(self):

    self.stop_words = set(stopwords.words("spanish"))
    # Esta variable va a cargar palabras del español que no aportan información
    # que sea importante para la función de los siguientes módulos,
    # por ejemplo, los artículos el, la, los, o preposiciones.

    self.nlp = spacy.load("es_core_news_sm") # Modelo de spaCy para el idioma
                                             # español.
    # Las palabras no relevantes se van a cargar en esta variable.

  def a1_ProcesarConsulta(self,consulta):

    # Ahora inicia la parte del procesamiento del texto
    #*******************************************************
    # 1. Aplica normalización a la consulta textual
    #*******************************************************
    consulta = consulta.lower() # Bajamos el texto recibido a minúsuclas

    #*******************************************************
    # 2. Aplica tokenización
    #*******************************************************
    tokens = word_tokenize(consulta) # Los tokens son para separar en palabras
                                    # individuales, aquí todavía incluye signos
                                    # ortográficos, solo se separan.
                                    # Esto divide las palabras en elementos
                                    # llamados token, 1 por cada palabra.

    #*******************************************************
    # 3. y 4. Elimina stopwords y aplica lematización
    #*******************************************************
    SetFinal = []   # Inicializamos lista final de palabras procesadas.

    for token in tokens: # Ahora vamos a recorrer cada palabra de la consulta.

      if token.isalnum(): # Este método isalnum, se encarga de filtrar solo texto y
                          # números dejando fuera signos.

        if token not in self.stop_words: # Vemos si el token o la palabra no está en la
                                         # lista de palabras no relevantes

          # Aplicamos lematización, para obtener la forma base de la palabra,
          # esto nos ayuda a reducir los plurales, verbos conjugados, etc.
          doc = self.nlp(token)
          lema = doc[0].lemma_

          # print(token, "->", doc[0].lemma_) Esto es para probar la lematización
          # comento para no integrarlo a nuestro código final, ya que no es
          # necesario

          SetFinal.append(lema) # Lo añadimos a la lista

    return SetFinal # La función retorna la lista de la raíz de cada token o palabra.
