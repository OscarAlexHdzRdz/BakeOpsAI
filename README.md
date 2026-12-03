# BakeOps AI - Proyecto Final

**07304488 - Oscar Alejandro Hernández Rodríguez**

El repositorio presenta los módulos desarrollados para el Proyecto Final de **BakeOps AI**.

La solución integra un chatbot NLP, un clasificador visual y un agente inteligente mediante una aplicación web desarrollada con Streamlit y una API REST implementada con Flask.

La aplicación contiene tres funciones principales:

- **Chatbot NLP:** permite realizar consultas relacionadas con recetas, inventarios, producción, calidad, responsables y procesos de la panadería.
- **Clasificador Visual:** permite cargar una imagen y clasificar el producto como Deforme, Normal, Sobrehorneado o Subhorneado.
- **Agente Inteligente:** permite ingresar texto, una imagen o ambos elementos al mismo tiempo, coordinando las capacidades de NLP y visión por computadora para generar una respuesta integrada.

La arquitectura de la solución es:

**Usuario → Streamlit → Flask API → NLP + Visión → Agente Inteligente**

El modelo visual fue entrenado mediante transferencia de aprendizaje con ResNet50. Para facilitar su ejecución en la aplicación desplegada, el modelo fue convertido de formato `.keras` a `.tflite`.

## Aplicación desplegada

**Aplicación web:**  
https://bakeopsai.streamlit.app/

**API REST Flask:**  
https://bakeopsai.onrender.com

**Código fuente:**  
https://github.com/OscarAlexHdzRdz/BakeOpsAI

## Importante antes de utilizar la aplicación

La API Flask utiliza el servicio gratuito de Render. Cuando el servicio lleva un tiempo sin utilizarse puede entrar en reposo.

Por este motivo, **la primera conexión puede tardar aproximadamente un minuto mientras Render vuelve a iniciar la API**.

Si al abrir la aplicación aparece que la API no está disponible:

1. Espere aproximadamente un minuto.
2. Recargue la aplicación de Streamlit.
3. Compruebe nuevamente el estado del sistema.

Una vez iniciada la API, la aplicación mostrará que los servicios se encuentran disponibles.

## Funciones disponibles

La aplicación permite realizar:

- Consultas mediante Chatbot NLP.
- Clasificación de imágenes.
- Ejecución del agente con solo texto.
- Ejecución del agente con solo imagen.
- Ejecución del agente utilizando texto e imagen simultáneamente.

El proyecto incorpora mecanismos básicos de manejo de errores y un endpoint `/health` para comprobar el estado de la API.

El documento técnico final, video de demostración, métricas, evidencias de pruebas y capturas de despliegue forman parte de la entrega final del proyecto.
