# import cv2
# import torch
# from transformers import (
#     VideoMAEImageProcessor,
#     VideoMAEForVideoClassification
# )

# MODEL_NAME = "MCG-NJU/videomae-base-finetuned-kinetics"

# VIOLENT_ACTIONS = {
#     "boxing",
#     "wrestling",
#     "high kick",
#     "side kick",
#     "punching bag",
#     "martial arts"
# }

# print("Loading model...")

# processor = VideoMAEImageProcessor.from_pretrained(MODEL_NAME)
# model = VideoMAEForVideoClassification.from_pretrained(MODEL_NAME)

# device = "cuda" if torch.cuda.is_available() else "cpu"

# model.to(device)
# model.eval()

# cap = cv2.VideoCapture(0)

# frames = []

# frame_count = 0

# while True:

#     ret, frame = cap.read()

#     if not ret:
#         break

#     display = frame.copy()

#     rgb = cv2.cvtColor(
#         frame,
#         cv2.COLOR_BGR2RGB
#     )

#     frames.append(rgb)

#     if len(frames) > 16:
#         frames.pop(0)

#     frame_count += 1

#     prediction = "Monitoring..."

#     # Run every 3 frames instead of every frame
#     if len(frames) == 16 and frame_count % 3 == 0:

#         inputs = processor(
#             frames,
#             return_tensors="pt"
#         )

#         inputs = {
#             k: v.to(device)
#             for k, v in inputs.items()
#         }

#         with torch.no_grad():
#             outputs = model(**inputs)

#         probs = torch.softmax(
#             outputs.logits,
#             dim=-1
#         )

#         pred = probs.argmax(-1).item()

#         label = model.config.id2label[pred]

#         confidence = probs[0][pred].item()

#         prediction = (
#             f"{label} "
#             f"{confidence:.2f}"
#         )

#         if (
#             label in VIOLENT_ACTIONS
#             and confidence > 0.15
#         ):

#             print(
#                 f"🚨 ALERT: "
#                 f"{label} "
#                 f"({confidence:.2f})"
#             )

#             cv2.putText(
#                 display,
#                 f"ALERT: {label}",
#                 (20, 50),
#                 cv2.FONT_HERSHEY_SIMPLEX,
#                 1,
#                 (0, 0, 255),
#                 3
#             )

#     cv2.putText(
#         display,
#         prediction,
#         (20, 100),
#         cv2.FONT_HERSHEY_SIMPLEX,
#         0.8,
#         (0, 255, 0),
#         2
#     )

#     cv2.imshow(
#         "Violence Detection",
#         display
#     )

#     if cv2.waitKey(1) & 0xFF == 27:
#         break

# cap.release()
# cv2.destroyAllWindows()




























import cv2
import torch
from transformers import (
    VideoMAEImageProcessor,
    VideoMAEForVideoClassification
)

MODEL_NAME = "MCG-NJU/videomae-base-finetuned-kinetics"

print("Loading model...")

processor = VideoMAEImageProcessor.from_pretrained(
    MODEL_NAME
)

model = VideoMAEForVideoClassification.from_pretrained(
    MODEL_NAME
)

device = (
    "cuda"
    if torch.cuda.is_available()
    else "cpu"
)

model.to(device)
model.eval()

cap = cv2.VideoCapture(0)

frames = []
frame_count = 0

last_prediction = "Monitoring..."

VIOLENT_KEYWORDS = [
    "boxing",
    "punch",
    "kick",
    "wrestling",
    "martial",
    "fight",
    "combat",
    "headbutting",
    "punching bag",
    "drop kicking"
]

while True:

    ret, frame = cap.read()

    if not ret:
        break

    display = frame.copy()

    rgb = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2RGB
    )

    frames.append(rgb)

    if len(frames) > 16:
        frames.pop(0)

    frame_count += 1

    if (
        len(frames) == 16
        and frame_count % 3 == 0
    ):

        inputs = processor(
            frames,
            return_tensors="pt"
        )

        inputs = {
            k: v.to(device)
            for k, v in inputs.items()
        }

        with torch.no_grad():
            outputs = model(**inputs)

        probs = torch.softmax(
            outputs.logits,
            dim=-1
        )

        pred = probs.argmax(-1).item()

        label = model.config.id2label[pred]

        confidence = probs[0][pred].item()

        last_prediction = (
            f"{label} "
            f"{confidence:.2f}"
        )

        # ALERT LOGIC
        is_violent = any(
            keyword in label.lower()
            for keyword in VIOLENT_KEYWORDS
        )

        if is_violent:

            print(
                f"🚨 ALERT: "
                f"{label} "
                f"({confidence:.2f})"
            )

            cv2.putText(
                display,
                f"ALERT: {label}",
                (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 255),
                3
            )

    cv2.putText(
        display,
        last_prediction,
        (20, 100),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    cv2.imshow(
        "Violence Detection",
        display
    )

    key = cv2.waitKey(1) & 0xFF

    if key == 27:  # ESC
        break

cap.release()
cv2.destroyAllWindows()