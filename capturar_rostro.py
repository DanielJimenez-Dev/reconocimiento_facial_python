import cv2
import os

# Configuración
nombre_usuario = "daniel"
carpeta_destino = f"data/{nombre_usuario}"
cap = cv2.VideoCapture(0)

# Cargamos un detector de rostros preentrenado (Haar Cascade)
face_classifier = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

print("Prepárate para la foto. Presiona 's' para guardar o 'q' para salir.")

while True:
    ret, frame = cap.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detectar rostros en el frame
    faces = face_classifier.detectMultiScale(gray, 1.3, 5)

    for x, y, w, h in faces:
        # Dibujar un cuadro verde donde detecta la cara
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        rostro_recortado = frame[y : y + h, x : x + w]

    cv2.imshow("Captura de Rostro - Daniel", frame)

    key = cv2.waitKey(1)
    if key == ord("s"):
        # Guardar la imagen recortada del rostro
        foto_path = os.path.join(carpeta_destino, "referencia.jpg")
        cv2.imwrite(foto_path, rostro_recortado)
        print(f"✅ Rostro guardado con éxito en: {foto_path}")
        break
    elif key == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
