🤖 Proyecto Polo: Real-Time Facial Recognition System

Polo es un sistema de visión artificial desarrollado en Python que integra detección e identificación biométrica en tiempo real. Este proyecto no solo implementa algoritmos de Inteligencia Artificial, sino que fue diseñado para superar limitaciones específicas de hardware y formatos de imagen en entornos Windows.

--

🛠️ Stack Tecnológico

1. Lenguaje: Python 3.11.

2. Visión Artificial: OpenCV (Open Source Computer Vision Library) para el procesamiento de frames y      manejo de hardware.

3. Deep Learning: dlib & Face_Recognition para la generación de encodings faciales de 128 dimensiones.

4. Procesamiento de Datos: Numpy para la manipulación de matrices de píxeles y estandarización de tipos de datos.

--

🏗️ Arquitectura y Flujo

1. Ingesta: Captura de video mediante el stream nativo de la webcam.

2. Pre-procesamiento: Conversión de espacio de color (BGR a RGB) y normalización de profundidad de bits (8-bit) para asegurar compatibilidad con el motor de inferencia.

3. Detección: Localización de coordenadas faciales mediante el modelo HOG (Histogram of Oriented Gradients).

4. Identificación: Comparación de vectores euclidianos entre el rostro en vivo y la base de datos local en data/.

--

🧠 Desafíos Técnicos y Soluciones (The Debugging Journey)

Crear a Polo fue un reto debido a varios obstáculos críticos:

- El Error de los 8-bits (RuntimeError): El hardware de la cámara integrada presentaba inconsistencias en la profundidad de color, disparando errores de tipo Unsupported image type.

- Solución: Se implementó un pipeline de normalización manual usando numpy y PIL para forzar cada frame a un formato uint8 puro antes de la inferencia.

- Falsos Positivos de VS Code (Linter): El analizador estático de VS Code no reconocía miembros dinámicos de cv2 (como VideoCapture).

- Solución: Configuración de extraPaths en el entorno virtual y supresión controlada de advertencias de Pylint para mantener un entorno de desarrollo limpio.

- Gestión de Entornos: Asegurar que las librerías pesadas como dlib funcionaran correctamente en un entorno aislado.

--

📁 Estructura del Repositorio

Plaintext
├── data/               # Base de datos de rostros conocidos (Daniel)
├── venv/               # Entorno virtual aislado
├── main.py             # Script principal de ejecución
└── .gitignore          # Exclusión de binarios y entornos

--

⚡ Ejecución Rápida

Bash
python main.py