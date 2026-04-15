import cv2
import mediapipe as mp

# 1. Inicializar MediaPipe Hands
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=2,             # Detectar hasta 2 manos
    min_detection_confidence=0.7,
    min_tracking_confidence=0.5
)

cap = cv2.VideoCapture(0)



while cap.isOpened():
    success, image = cap.read()
    if not success:
        break

    # Voltear la imagen horizontalmente para un efecto espejo natural
    image = cv2.flip(image, 1)

    # MediaPipe necesita RGB, OpenCV usa BGR
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    results = hands.process(image_rgb)
    suma = 0
    if results.multi_hand_landmarks:

        # Iterar sobre cada mano detectada
        derecha = []
        izquierda = []
        for hand_landmarks, handedness in zip(results.multi_hand_landmarks, results.multi_handedness):

            # Dibujar los puntos de la mano en pantalla
            mp_drawing.draw_landmarks(image, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            # Obtener etiqueta: "Left" o "Right"
            label = handedness.classification[0].label
            print(label)
            landmarks = hand_landmarks.landmark

            fingers = []

            # --- Lógica para el PULGAR ---
            # El pulgar es especial: comparamos la punta (4) con el nudillo (3) en el eje X
            # Dependiendo de la mano, "abierto" es una dirección distinta
            if label == "Right":
                if landmarks[4].x < landmarks[3].x: fingers.append(1)
                else: fingers.append(0)
            else: # Mano Izquierda
                if landmarks[4].x > landmarks[3].x: fingers.append(1)
                else: fingers.append(0)

            # --- Lógica para los otros 4 DEDOS (Índice, Corazón, Anular, Meñique) ---
            # Comparamos la punta (Tip) con el nudillo superior (PIP) en el eje Y
            tip_ids = [8, 12, 16, 20]
            pip_ids = [6, 10, 14, 18]

            for tip, pip in zip(tip_ids, pip_ids):
                if landmarks[tip].y < landmarks[pip].y:
                    fingers.append(1) # Abierto
                else:
                    fingers.append(0) # Cerrado

            # Calcular total de dedos abiertos de esta mano
            total_fingers = fingers.count(1)
            suma = suma + total_fingers

            # --- Mostrar info en pantalla ---
            # Obtener coordenadas de la muñeca para poner el texto cerca
            x_pos = int(landmarks[0].x * image.shape[1])
            y_pos = int(landmarks[0].y * image.shape[0])

            if label == "Right":
                cv2.putText(image,"Derecha", (x_pos, y_pos - 20), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)
                derecha = fingers

            elif label == "Left":
                cv2.putText(image,"Izquierda", (x_pos, y_pos - 20), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)
                izquierda = fingers

        print("Número de dedos")
        print(derecha)
        print(izquierda)
        print(suma)
        if suma == 1:
            ruta = "archivos/1.png"
        elif suma == 2:
            ruta = "archivos/2.png"
        elif suma == 3 and derecha == [1,1,1,0,0]:
            ruta = "archivos/hamster.jpg"
        elif suma == 3 and izquierda == [1,1,1,0,0]:
            ruta = "archivos/hamster.jpg"
        elif suma == 3:
            ruta = "archivos/3.png"
        elif suma == 4:
            ruta = "archivos/4.png"
        elif suma == 5:
            ruta = "archivos/5.png"
        elif suma == 6:
            ruta = "archivos/6.png"
        elif suma == 7:
            ruta = "archivos/7.png"
        elif suma == 8:
            ruta = "archivos/8.png"
        elif suma == 9:
            ruta = "archivos/9.png"
        elif suma == 10:
            ruta = "archivos/10.png"
        else:
            ruta = "archivos/sinmanos.jpg"


        foto = cv2.imread(ruta, cv2.IMREAD_COLOR)
        resized_image = cv2.resize(foto, (640, 480))
        cv2.imshow("Salida imagen", resized_image   )

    else:
        ruta=  "archivos/Portada.jpg"
        foto = cv2.imread(ruta, cv2.IMREAD_COLOR)
        resized_image = cv2.resize(foto, (640, 480))
        cv2.imshow("Salida imagen", resized_image   )
        cv2.putText(image,"No hay ninguna mano", (30,30), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

    # Mostrar la ventana
    cv2.imshow('Deteccion de Dedos - 2 Manos', image)

    if cv2.waitKey(1) & 0xFF == 27: # Presiona ESC para salir
        break

cap.release()
cv2.destroyAllWindows()
