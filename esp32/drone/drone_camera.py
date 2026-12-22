import cv2
import os

IMAGE_FOLDER = "drone_images"

os.makedirs(IMAGE_FOLDER, exist_ok=True)

def process_drone_image(image_path):

    image = cv2.imread(image_path)

    if image is None:
        print("Image not found")
        return

    resized = cv2.resize(image, (640, 640))

    output = os.path.join(
        IMAGE_FOLDER,
        "processed_crop.jpg"
    )

    cv2.imwrite(output, resized)

    print("Drone image processed:", output)

if __name__ == "__main__":
    process_drone_image("crop.jpg")
