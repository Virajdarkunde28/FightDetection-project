import cv2

# Open the default camera (usually webcam 0)
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Error: Could not access the camera.")
    exit()

while True:
    ret, frame = camera.read()

    if not ret:
        print("Failed to grab frame.")
        break

    # Display the camera feed
    cv2.imshow("Laptop Camera", frame)

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()