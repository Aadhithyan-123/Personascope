import cv2
import torch
import numpy as np
from deepface import DeepFace
from PIL import Image
import matplotlib.pyplot as plt

# Check if GPU is available
device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"🔥 Using device: {device}")

# Load face detection model (OpenCV)
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# Analyze emotions from an image
def analyze_image(image_path):
    print(f"\n📸 Analyzing Image: {image_path}")

    # Load image
    image = cv2.imread(image_path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Detect faces
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(50, 50))

    if len(faces) == 0:
        print("❌ No faces detected.")
        return None

    # Analyze emotions using DeepFace
    try:
        analysis = DeepFace.analyze(image_path, actions=['emotion'], enforce_detection=False)
    except Exception as e:
        print(f"⚠️ DeepFace Error: {e}")
        return None

    return analysis

# Provide personality insights based on emotions
def provide_insights(analysis):
    if not analysis:
        return

    print("\n🔍 **Emotion Analysis:**")
    for face in analysis:
        dominant_emotion = face['dominant_emotion']
        emotions = face['emotion']

        print(f"\n👤 **Face Detected**")
        for emotion, score in emotions.items():
            print(f"   {emotion.capitalize()}: {score:.2f}")

        print(f"\n🎭 **Dominant Emotion:** {dominant_emotion.capitalize()}")

        # Personality Insights
        print("\n🧠 **Personality Insights:**")
        if dominant_emotion == "happy":
            print("   😊 You seem joyful! Happiness attracts positive energy and people.")
        elif dominant_emotion == "sad":
            print("   💙 You seem sad. Expressing emotions can help, consider talking to someone.")
        elif dominant_emotion == "angry":
            print("   🔥 Anger detected. Try deep breathing or taking a break to cool down.")
        elif dominant_emotion == "neutral":
            print("   😐 You seem calm and composed. Keep up the balanced mindset!")
        elif dominant_emotion == "fear":
            print("   😨 Anxiety detected. Try mindfulness exercises for relaxation.")

# Capture image using webcam
def capture_webcam():
    print("\n📷 Opening Webcam... Press 's' to capture, 'q' to exit.")

    cam = cv2.VideoCapture(0)
    while True:
        ret, frame = cam.read()
        if not ret:
            print("⚠️ Failed to capture image.")
            break

        cv2.imshow("Webcam - Press 's' to save", frame)
        key = cv2.waitKey(1) & 0xFF

        if key == ord('s'):
            image_path = "captured_image.jpg"
            cv2.imwrite(image_path, frame)
            print(f"✅ Image saved as {image_path}")
            cam.release()
            cv2.destroyAllWindows()
            return image_path
        elif key == ord('q'):
            print("❌ Exiting Webcam.")
            cam.release()
            cv2.destroyAllWindows()
            return None

# Main menu for options
def main():
    while True:
        print("\n🔹 Choose an option:")
        print("1️⃣ Analyze an Image File")
        print("2️⃣ Capture Image from Webcam")
        print("3️⃣ Exit")
        choice = input("Enter your choice (1/2/3): ")

        if choice == "1":
            image_path = input("\n📁 Enter the path of the image: ")
            analysis = analyze_image(image_path)
            provide_insights(analysis)

        elif choice == "2":
            image_path = capture_webcam()
            if image_path:
                analysis = analyze_image(image_path)
                provide_insights(analysis)

        elif choice == "3":
            print("\n👋 Exiting program. Take care!")
            break

        else:
            print("❌ Invalid choice. Please enter 1, 2, or 3.")

# Run script
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n⏹️ Exiting program gracefully. Goodbye! 👋")