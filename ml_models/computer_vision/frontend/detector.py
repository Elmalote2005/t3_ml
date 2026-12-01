import cv2

clasificador = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
cap = cv2.VideoCapture(0)

print("Cámara encendida. Presiona 'q' en la ventana para salir")

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    gris = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    rostros = clasificador.detectMultiScale(
        gris,
        scaleFactor=1.1,
        minNeighbors=4,
        minSize=(60, 60)
    )
    
    for (x, y, w, h) in rostros:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 3)
    
    cv2.putText(frame, f"Rostros: {len(rostros)}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    
    cv2.imshow("Detector de Rostros — Tiempo Real", frame)
    
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
