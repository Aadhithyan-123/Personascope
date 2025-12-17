import cv2
import numpy as np
import mediapipe as mp
from deepface import DeepFace

# Initialize Mediapipe for facial detection
mp_face_detection = mp.solutions.face_detection
face_detection = mp_face_detection.FaceDetection(min_detection_confidence=0.5)

# 🎥 Capture Image from Webcam
def capture_image():
    cap = cv2.VideoCapture(0)
    print("\n📸 Press 'SPACE' to capture image, 'Q' to quit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("❌ Camera not detected!")
            break

        cv2.imshow("Press SPACE to capture", frame)
        key = cv2.waitKey(1)

        if key == 32:  # Spacebar to capture image
            cv2.imwrite("captured_image.jpg", frame)
            print("✅ Image Captured!")
            break
        elif key == ord("q"):  # Quit
            break

    cap.release()
    cv2.destroyAllWindows()

# 🧠 Analyze Facial Expressions & Body Language
def analyze_image():
    image = cv2.imread("captured_image.jpg")
    if image is None:
        print("❌ No image found! Capture an image first.")
        return

    # Convert image to RGB for analysis
    rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    results = face_detection.process(rgb_image)

    if not results.detections:
        print("😕 No face detected. Try again with better lighting.")
        return

    # 🔍 Emotion Analysis with DeepFace
    try:
        analysis = DeepFace.analyze(image, actions=["emotion"], enforce_detection=False)
        detected_emotion = analysis[0]["dominant_emotion"]
    except Exception as e:
        print(f"❌ DeepFace Error: {e}")
        detected_emotion = "neutral"

    print(f"\n🔍 **Detected Emotion:** {detected_emotion.upper()}\n")

    # Provide feedback based on detected emotion
    provide_reaction_feedback(detected_emotion)

# 🧠 Provide Feedback Based on Facial Expressions & Voice
def provide_reaction_feedback(emotion):
    print("\n🧠 **Feedback Based on Your Reactions:**\n")

    if emotion in ["happy", "joy"]:
        print("   ✅ You look confident and engaging! Keep it up.")
        print("   🎤 Maintain eye contact and a steady voice for stronger presence.")

    elif emotion in ["angry", "frustrated"]:
        print("   ⚠️ Your expression looks tense or aggressive.")
        print("   🔹 Try relaxing your facial muscles and using softer expressions.")

    elif emotion in ["sad", "neutral"]:
        print("   😐 Your expression seems low-energy.")
        print("   🎤 Add more enthusiasm in your voice and body language.")

    elif emotion in ["surprised"]:
        print("   😮 You look slightly surprised or uncertain.")
        print("   🎤 Slow down and take deep breaths to stay composed.")

    elif emotion in ["fear", "nervous"]:
        print("   😟 You seem nervous.")
        print("   ✅ Keep your posture upright and practice deep breathing for confidence.")

    else:
        print("   🤔 Expression not clear. Try using more natural facial engagement.")

    # Additional Tips for Interviews & Public Speaking
    print("\n💡 **General Tips for Improvement:**")
    print("   ✅ Maintain open, relaxed posture.")
    print("   ✅ Use facial expressions naturally to match your message.")
    print("   ✅ Smile slightly to appear more engaging.")

# 🎯 Main Function
def main():
    while True:
        print("\n🔹 Choose an option:")
        print("1️⃣ Capture Image & Analyze Reactions")
        print("2️⃣ Exit")

        choice = input("Enter your choice (1/2): ")

        if choice == "1":
            capture_image()
            analyze_image()
        elif choice == "2":
            print("👋 Exiting program gracefully. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please enter 1 or 2.")

if __name__ == "__main__":
    main()