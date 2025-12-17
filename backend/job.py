import random
import speech_recognition as sr
from difflib import get_close_matches

# 🔹 Job and Skills Database (Expanded)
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

# 🔹 Function to find closest matching job
def predict_job(user_input):
    words = user_input.lower().split()
    best_match = None
    highest_score = 0

    for job, skills in JOBS_SKILLS.items():
        matched_skills = get_close_matches(words[0], skills, n=1, cutoff=0.5)
        if matched_skills:
            return job, 0.9  # Confidence score

    return None, 0

# 🔹 Voice Input Function
def get_voice_input():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("\n🎤 Speak your skills or interests...")
        recognizer.adjust_for_ambient_noise(source)
        try:
            audio = recognizer.listen(source)
            user_speech = recognizer.recognize_google(audio)
            print(f"🗣️ You said: {user_speech}")
            return user_speech.lower().strip()
        except sr.UnknownValueError:
            print("❌ Could not understand the audio. Try again.")
            return None
        except sr.RequestError:
            print("❌ Error connecting to speech recognition service.")
            return None

# 🔹 Main Program
def career_prediction():
    while True:
        print("\n🔹 Choose an option:")
        print("1️⃣ Enter text for job prediction")
        print("2️⃣ Speak for real-time career analysis")
        print("3️⃣ Exit")
        choice = input("Enter your choice (1/2/3): ").strip()

        if choice == "1":
            user_input = input("Enter your skills or interests: ").lower().strip()
        elif choice == "2":
            user_input = get_voice_input()
            if user_input is None:
                continue  # Retry if no valid speech input
        elif choice == "3":
            print("🚀 Exiting... Have a great day!")
            break
        else:
            print("❌ Invalid choice. Please enter 1, 2, or 3.")
            continue

        # Predict job
        best_job, confidence = predict_job(user_input)

        if best_job:
            print(f"\n💼 **Suggested Job Role:** {best_job} (Confidence: {confidence})")
            print(f"📌 **Skills Needed:** {', '.join(JOBS_SKILLS[best_job])}")
        else:
            print("❌ No exact match found. Try entering different skills.")

# 🔹 Run the Program
career_prediction()