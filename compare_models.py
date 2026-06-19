import cv2
from ultralytics import YOLO

model1 = YOLO("models/yolov8n-activity.pt")
model2 = YOLO("models/yolov8n-activity1.pt")

cap = cv2.VideoCapture(0)

while True:

    ret, frame = cap.read()

    if not ret:
        break

    results1 = model1(frame, verbose=False)
    results2 = model2(frame, verbose=False)

    # --------------------------
    # MODEL 1 (fight)
    # --------------------------

    fight_detected = False

    for box in results1[0].boxes:

        conf = float(box.conf[0])

        if conf > 0.50:

            fight_detected = True

            print(
                f"[MODEL1] FIGHT DETECTED "
                f"Confidence={conf:.2f}"
            )

    # --------------------------
    # MODEL 2 (violence)
    # --------------------------

    violence_detected = False

    for box in results2[0].boxes:

        cls = int(box.cls[0])
        conf = float(box.conf[0])

        class_name = model2.names[cls]

        if class_name == "violence" and conf > 0.50:

            violence_detected = True

            print(
                f"[MODEL2] VIOLENCE DETECTED "
                f"Confidence={conf:.2f}"
            )

    # --------------------------
    # COMPARE
    # --------------------------

    if fight_detected and violence_detected:

        print(">>> BOTH MODELS DETECTED VIOLENCE <<<")

    elif fight_detected:

        print(">>> ONLY MODEL1 DETECTED FIGHT <<<")

    elif violence_detected:

        print(">>> ONLY MODEL2 DETECTED VIOLENCE <<<")

    frame1 = results1[0].plot()
    frame2 = results2[0].plot()

    cv2.imshow("Model1-Fight", frame1)
    cv2.imshow("Model2-Violence", frame2)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()