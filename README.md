# \# BakeOps AI - Proyecto Final

# 

# \*\*07304488 - Oscar Alejandro Hernández Rodríguez\*\*

# 

# El repositorio presenta los módulos desarrollados para el Proyecto Final de \*\*BakeOps AI\*\*.

# 

# La solución integra un chatbot NLP, un clasificador visual y un agente inteligente mediante una aplicación web desarrollada con Streamlit y una API REST implementada con Flask.

# 

# La aplicación contiene tres funciones principales:

# 

# \*\*Chatbot NLP:\*\* permite realizar consultas relacionadas con recetas, inventarios, producción, calidad, responsables y procesos de la panadería.

# 

# \*\*Clasificador Visual:\*\* permite cargar una imagen y clasificar el producto como Deforme, Normal, Sobrehorneado o Subhorneado.

# 

# \*\*Agente Inteligente:\*\* permite ingresar texto, una imagen o ambos elementos al mismo tiempo, coordinando las capacidades de NLP y visión por computadora para generar una respuesta integrada.

# 

# La arquitectura de la solución es:

# 

# \*\*Usuario → Streamlit → Flask API → Agente Inteligente → NLP + Visión\*\*

# 

# El modelo visual fue entrenado utilizando transferencia de aprendizaje con ResNet50. Para facilitar su ejecución en la aplicación desplegada, el modelo fue convertido de formato `.keras` a `.tflite`.

# 

# \## Aplicación desplegada

# 

# \*\*Aplicación web Streamlit:\*\*  

# https://bakeopsai.streamlit.app/

# 

# \*\*API REST Flask:\*\*  

# https://bakeopsai.onrender.com

# 

# \*\*Código fuente en GitHub:\*\*  

# https://github.com/OscarAlexHdzRdz/BakeOpsAI

# 

# \## Importante antes de utilizar la aplicación

# 

# La API Flask se encuentra desplegada utilizando una instancia gratuita de Render.

# 

# Render pone en reposo los servicios gratuitos después de un periodo sin recibir tráfico. Por este motivo, al abrir BakeOps AI después de un periodo de inactividad, \*\*la primera conexión puede tardar aproximadamente un minuto mientras Render vuelve a iniciar la API\*\*.

# 

# Si al abrir la aplicación aparece temporalmente que la API no está disponible:

# 

# 1\. Espere aproximadamente un minuto.

# 2\. Recargue la aplicación de Streamlit.

# 3\. Compruebe nuevamente el estado del sistema.

# 

# Una vez que la API se encuentre activa, la barra lateral mostrará que los servicios están disponibles.

# 

# \## Funciones disponibles

# 

# La aplicación permite probar:

# 

# \- Consultas mediante Chatbot NLP.

# \- Clasificación de imágenes.

# \- Agente inteligente con solo texto.

# \- Agente inteligente con solo imagen.

# \- Agente inteligente utilizando texto e imagen simultáneamente.

# 

# El proyecto incorpora mecanismos básicos de manejo de errores y un endpoint `/health` para comprobar el estado de los servicios.

# 

# El documento técnico final, video de demostración, métricas, evidencias de pruebas y capturas de despliegue forman parte de la entrega final del proyecto.

