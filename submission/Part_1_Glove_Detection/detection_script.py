import os
import json
import cv2
from ultralytics import YOLO

model = YOLO("runs/detect/train/weights/best.pt")

input_folder = "input_images"
output_folder = "output"
log_folder = "logs"

os.makedirs(output_folder, exist_ok=True)
os.makedirs(log_folder, exist_ok=True)

for img_name in os.listdir(input_folder):
    if not img_name.endswith(".jpg"):
        continue

    img_path = os.path.join(input_folder, img_name)
    results = model(img_path)[0]

    image = cv2.imread(img_path)
    detections = []

    for box in results.boxes:
        x1, y1, x2, y2 = map(int, box.xyxy[0])
        conf = float(box.conf[0])
        cls = int(box.cls[0])

        label = "gloved_hand" if cls == 0 else "bare_hand"

        detections.append({
            "label": label,
            "confidence": round(conf, 2),
            "bbox": [x1, y1, x2, y2]
        })

        cv2.rectangle(image, (x1, y1), (x2, y2), (0,255,0), 2)
        cv2.putText(image, f"{label} {conf:.2f}",
                    (x1, y1 - 5),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,255,0), 2)

    cv2.imwrite(os.path.join(output_folder, img_name), image)

    with open(os.path.join(log_folder, img_name + ".json"), "w") as f:
        json.dump({
            "filename": img_name,
            "detections": detections
        }, f, indent=2)
