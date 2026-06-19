from ultralytics import YOLO

models = [
    "models/yolov8n-activity.pt",
    "models/yolov8n-activity1.pt"
]

for model_path in models:

    print("\n" + "=" * 50)
    print("MODEL:", model_path)

    model = YOLO(model_path)

    print("\nTask Type:")
    print(model.task)

    print("\nClasses:")
    print(model.names)

    print("\nModel Type:")
    print(type(model.model))

print("\nDone.")