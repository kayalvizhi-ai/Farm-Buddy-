from ultralytics import YOLO
import cv2

model = YOLO("farm_buddy.pt")

def detect_crop_problems(image_path):

    image = cv2.imread(image_path)

    if image is None:
        print("Invalid image")
        return

    results = model.predict(
        source=image,
        conf=0.35
    )

    for result in results:

        for box in result.boxes:

            class_id = int(box.cls[0])

            confidence = float(box.conf[0])

            label = model.names[class_id]

            print("Detection:", label)
            print("Confidence:", round(confidence, 2))

    return results

if __name__ == "__main__":
    detect_crop_problems("crop.jpg")
