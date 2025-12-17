import random
import speech_recognition as sr
import faiss
import numpy as np
from difflib import get_close_matches
import threading

# 🔹 Job and Skills Database
JOBS_SKILLS = {
    "Software Engineer": ["Python", "Java", "C++", "Data Structures", "Algorithms"],
    "AI Engineer": ["Machine Learning", "Deep Learning", "Neural Networks", "AI", "Computer Vision"],
    "Data Scientist": ["Python", "R", "Statistics", "SQL", "Data Visualization"],
    "Cybersecurity Analyst": ["Network Security", "Ethical Hacking", "Penetration Testing"],
    "Cloud Engineer": ["AWS", "Azure", "GCP", "Docker", "Kubernetes"],
    "Graphic Designer": ["Adobe Photoshop", "Illustrator", "UI/UX Design", "Creativity"],
    "Teacher": ["Education", "Lesson Planning", "Public Speaking", "Teaching"],
    "Healthcare Worker": ["Patient Care", "Medical Knowledge", "Compassion", "First Aid"],
    "Psychologist": ["Mental Health", "Therapy", "Counseling", "Communication"],
    "Marketing Manager": ["Marketing", "Advertising", "SEO", "Brand Strategy"],
    "Digital Marketer": ["Social Media", "SEO", "Google Ads", "Content Marketing"],
    "Sales Manager": ["Sales", "Negotiation", "Customer Service", "CRM"],
    "Software Engineer": ["Python", "Java", "C++", "Data Structures", "Algorithms"],
    "AI Engineer": ["Machine Learning", "Deep Learning", "Neural Networks", "AI", "Computer Vision"],
    "Data Scientist": ["Python", "R", "Statistics", "SQL", "Data Visualization"],
    "Cybersecurity Analyst": ["Network Security", "Ethical Hacking", "Penetration Testing"],
    "Cloud Engineer": ["AWS", "Azure", "GCP", "Docker", "Kubernetes"],
    "Graphic Designer": ["Adobe Photoshop", "Illustrator", "UI/UX Design", "Creativity"],
    "Teacher": ["Education", "Lesson Planning", "Public Speaking", "Teaching"],
    "Healthcare Worker": ["Patient Care", "Medical Knowledge", "Compassion", "First Aid"],
    "Psychologist": ["Mental Health", "Therapy", "Counseling", "Communication"],
    "Marketing Manager": ["Marketing", "Advertising", "SEO", "Brand Strategy"],
    "Digital Marketer": ["Social Media", "SEO", "Google Ads", "Content Marketing"],
    "Sales Manager": ["Sales", "Negotiation", "Customer Service", "CRM"],
    "Software Engineer": ["Python", "Java", "C++", "Data Structures", "Algorithms"],
    "AI Engineer": ["Machine Learning", "Deep Learning", "Neural Networks", "AI", "Computer Vision"],
    "Data Scientist": ["Python", "R", "Statistics", "SQL", "Data Visualization"],
    "NLP Specialist": ["Natural Language Processing", "AI", "Chatbots", "Text Processing"],
    "Deep Learning Engineer": ["Deep Learning", "TensorFlow", "PyTorch", "AI", "Neural Networks"],
    "Cybersecurity Analyst": ["Network Security", "Ethical Hacking", "Penetration Testing"],
    "Cloud Engineer": ["AWS", "Azure", "GCP", "Docker", "Kubernetes"],
    "Entrepreneur": ["Business Strategy", "Sales", "Marketing", "Leadership"],
    "Graphic Designer": ["Adobe Photoshop", "Illustrator", "UI/UX Design", "Creativity"],
    "Teacher": ["Education", "Lesson Planning", "Public Speaking", "Teaching"],
    "Healthcare Worker": ["Patient Care", "Medical Knowledge", "Compassion", "First Aid"],
    "Psychologist": ["Mental Health", "Therapy", "Counseling", "Communication"],
    "Nurse": ["Patient Care", "Medical Knowledge", "Nursing"],
    "Doctor": ["Medical Knowledge", "Diagnosis", "Surgery", "Treatment"],
    "Software Engineer": ["Python", "Java", "C++", "Data Structures", "Algorithms", "System Design", "Git"],
    "AI/ML Engineer": ["Machine Learning", "Deep Learning", "TensorFlow", "PyTorch", "Data Science", "NLP"],
    "Data Scientist": ["Python", "R", "Statistics", "SQL", "Data Visualization", "Big Data"],
    "Cybersecurity Analyst": ["Network Security", "Ethical Hacking", "Penetration Testing", "Encryption"],
    "Cloud Engineer": ["AWS", "Azure", "GCP", "Kubernetes", "Docker", "Terraform", "DevOps"],
    "Blockchain Developer": ["Solidity", "Smart Contracts", "Ethereum", "DeFi", "Cryptography", "Web3.js"],
    "Game Developer": ["Unity", "Unreal Engine", "C#", "C++", "Game Physics", "3D Modeling"],
    "Robotics Engineer": ["Embedded Systems", "ROS", "Python", "C++", "Control Systems"],
    "Doctor": ["Medical Knowledge", "Patient Care", "Diagnosis", "Surgery", "Clinical Skills"],
    "Nurse": ["Patient Care", "Medical Knowledge", "Critical Thinking", "Communication"],
    "Lawyer": ["Legal Knowledge", "Research", "Argumentation", "Negotiation", "Public Speaking"],
    "Financial Analyst": ["Finance", "Data Analysis", "Accounting", "Investment Strategies"],
    "Marketing Manager": ["SEO", "Digital Marketing", "Content Creation", "Analytics"],
    "Graphic Designer": ["Adobe Photoshop", "Illustrator", "UI/UX Design", "Creativity"],
    "Content Writer": ["Writing", "SEO", "Editing", "Research"],
    "Entrepreneur": ["Business Strategy", "Sales", "Marketing", "Leadership", "Networking"],
    "Teacher": ["Education", "Lesson Planning", "Communication", "Patience"],
    "Mechanical Engineer": ["CAD", "MATLAB", "SolidWorks", "Thermodynamics"],
    "Electrical Engineer": ["Circuit Design", "Embedded Systems", "Power Systems"],
    "Civil Engineer": ["AutoCAD", "Structural Analysis", "Construction Management"],
    "Pharmacist": ["Medicine", "Pharmacology", "Patient Counseling"],
    "Psychologist": ["Mental Health", "Counseling", "Therapy"],
    "Chef": ["Cooking", "Food Safety", "Creativity", "Menu Planning"],
    "Pilot": ["Aviation", "Navigation", "Meteorology"],
    "Journalist": ["Writing", "Investigation", "Communication"],
    "Architect": ["AutoCAD", "3D Design", "Building Planning"],
    "Event Planner": ["Organization", "Budgeting", "Negotiation"],
    "HR Manager": ["Recruitment", "Communication", "Employee Relations"],
    "Social Media Manager": ["Content Creation", "Marketing", "Analytics"],
}

# 🔹 Preprocess job skills for vectorization
def create_skill_vectors():
    all_skills = list(set(skill for skills in JOBS_SKILLS.values() for skill in skills))
    skill_to_index = {skill: idx for idx, skill in enumerate(all_skills)}

    skill_vectors = []
    job_titles = []

    for job, skills in JOBS_SKILLS.items():
        vector = np.zeros(len(all_skills))
        for skill in skills:
            if skill in skill_to_index:
                vector[skill_to_index[skill]] = 1
        skill_vectors.append(vector)
        job_titles.append(job)

    return np.array(skill_vectors, dtype=np.float32), job_titles

# 🔹 Initialize FAISS index for fast similarity search
def initialize_faiss():
    skill_vectors, job_titles = create_skill_vectors()
    index = faiss.IndexFlatL2(skill_vectors.shape[1])
    index.add(skill_vectors)
    return index, skill_vectors, job_titles

index, skill_vectors, job_titles = initialize_faiss()

# 🔹 Function to find closest matching job
def predict_job(user_input):
    words = user_input.lower().split()
    query_vector = np.zeros(skill_vectors.shape[1])

    for word in words:
        for i, skill in enumerate(skill_vectors[0]):
            if word in JOBS_SKILLS.values():
                query_vector[i] = 1

    query_vector = np.expand_dims(query_vector, axis=0)
    _, indices = index.search(query_vector, 1)

    if indices[0][0] != -1:
        return job_titles[indices[0][0]], 0.95  # Confidence score

    return None, 0

# 🔹 Voice Input Function (Continuous Listening)
def continuous_voice_recognition():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("\n🎤 Speak your skills or interests (Say 'exit' to stop)...")
        recognizer.adjust_for_ambient_noise(source)
        while True:
            try:
                audio = recognizer.listen(source)
                user_speech = recognizer.recognize_google(audio)
                print(f"🗣️ You said: {user_speech}")
                
                if "exit" in user_speech.lower():
                    print("🚀 Stopping voice recognition...")
                    break

                best_job, confidence = predict_job(user_speech)
                if best_job:
                    print(f"\n💼 **Suggested Job Role:** {best_job} (Confidence: {confidence})")
                    print(f"📌 **Skills Needed:** {', '.join(JOBS_SKILLS[best_job])}")
                else:
                    print("❌ No exact match found. Try again.")

            except sr.UnknownValueError:
                print("❌ Could not understand the audio. Try again.")
            except sr.RequestError:
                print("❌ Error connecting to speech recognition service.")

# 🔹 Real-Time Text Input
def real_time_text_input():
    while True:
        user_input = input("\n📝 Enter your skills or type 'exit' to quit: ").strip().lower()
        if user_input == "exit":
            print("🚀 Exiting...")
            break
        
        best_job, confidence = predict_job(user_input)
        if best_job:
            print(f"\n💼 **Suggested Job Role:** {best_job} (Confidence: {confidence})")
            print(f"📌 **Skills Needed:** {', '.join(JOBS_SKILLS[best_job])}")
        else:
            print("❌ No exact match found. Try again.")

# 🔹 Main Function with Multi-threading for Real-Time Inputs
def career_prediction():
    print("\n🔹 Choose an option:")
    print("1️⃣ Enter text for real-time job prediction")
    print("2️⃣ Speak for real-time career analysis")
    print("3️⃣ Exit")
    
    choice = input("Enter your choice (1/2/3): ").strip()
    
    if choice == "1":
        real_time_text_input()
    elif choice == "2":
        voice_thread = threading.Thread(target=continuous_voice_recognition)
        voice_thread.start()
        voice_thread.join()
    elif choice == "3":
        print("🚀 Exiting... Have a great day!")
    else:
        print("❌ Invalid choice. Please enter 1, 2, or 3.")

# 🔹 Run the Program
career_prediction()