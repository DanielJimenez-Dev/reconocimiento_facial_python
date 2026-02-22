# pylint: skip-file
import cv2

# 1. Cargar modelos
detector = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)
reconocedor = cv2.face.LBPHFaceRecognizer_create()
reconocedor.read("modelo_polo.xml")  # Lee lo que aprendió en el paso anterior

video_capture = cv2.VideoCapture(0)

while True:
    ret, frame = video_capture.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    caras = detector.detectMultiScale(gray, 1.1, 5)

    for x, y, w, h in caras:
        id_usuario, confianza = reconocedor.predict(gray[y : y + h, x : x + w])

        # Si la confianza es baja, es que se parece más a la foto
        if confianza < 70:
            nombre = "DANIEL"
            color = (0, 255, 0)  # Verde
        else:
            nombre = "DESCONOCIDO"
            color = (0, 0, 255)  # Rojo

        cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)
        cv2.putText(
            frame, f"{nombre}", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2
        )

    cv2.imshow("Proyecto Polo - Final", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

video_capture.release()
cv2.destroyAllWindows()
