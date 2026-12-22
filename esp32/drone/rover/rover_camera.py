import cv2
import os

os.makedirs("rover_images", exist_ok=True)

camera = cv2.VideoCapture(0)

def capture_crop():

    ret, frame = camera.read()

    if ret:

        filename = "rover_images/crop.jpg"

        cv2.imwrite(filename, frame)

        print("Rover image captured")

        return filename

    print("Camera error")
    return None

if __name__ == "__main__":
    capture_crop()
    camera.release()
