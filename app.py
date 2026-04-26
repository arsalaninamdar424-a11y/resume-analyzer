import re

# Required skills (can customize)
REQUIRED_SKILLS = [
    "python", "java", "c++",
    "data structures", "algorithms",
    "sql", "flask", "django",
    "machine learning", "git"
]

# Load resume
def load_resume():
    try:
        with open("resume.txt", "r") as f:
            return f.read().lower()
    except:
        print("Resume file not found!")
        return ""

# Extract skills
def analyze_resume(text):
    found = []
    missing = []

    for skill in REQUIRED_SKILLS:
        if re.search(rf"\b{skill}\b", text):
            found.append(skill)
        else:
            missing.append(skill)

    score = int((len(found) / len(REQUIRED_SKILLS)) * 100)

    return found, missing, score

# Suggestions
def suggestions(missing):
    print("\n💡 Suggestions:")
    for skill in missing:
        print(f"- Add {skill} to improve your resume")

# Main
def main():
    print("🚀 AI Resume Analyzer")

    text = load_resume()
    if not text:
        return

    found, missing, score = analyze_resume(text)

    print("\n✅ Found Skills:")
    print(", ".join(found))

    print("\n❌ Missing Skills:")
    print(", ".join(missing))

    print(f"\n📊 Resume Score: {score}%")

    suggestions(missing)

if __name__ == "__main__":
    main()