# pylint: skip-file
import cv2
import numpy as np
import os

# 1. Rutas
ruta_foto = "data/daniel/referencia.jpg"
detector = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)
reconocedor = cv2.face.LBPHFaceRecognizer_create()

# 2. Leer la foto
img = cv2.imread(ruta_foto, cv2.IMREAD_GRAYSCALE)
caras = detector.detectMultiScale(img, 1.1, 5)

for x, y, w, h in caras:
    rostro = img[y : y + h, x : x + w]
    # Entrenamos con tu rostro (ID 1 para Daniel)
    reconocedor.train([rostro], np.array([1]))
    reconocedor.save("modelo_polo.xml")
    print("--- POLO HA MEMORIZADO TU ROSTRO ---")
