import os
import pdfplumber
import matplotlib.pyplot as plt
from analyzer import analyze_resume
from utils import extract_name


#📄READ PDF
def read_pdf(path):
    text = ""
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            content = page.extract_text()
            if content:
                text += content + "\n"
    return text


#🔃LOAD SKILLS
def load_skills(csv_file):
    skills = []

    if not os.path.exists(csv_file):
        return skills

    with open(csv_file, "r") as f:
        next(f)
        for line in f:
            parts = line.strip().split(",")
            if len(parts) == 3:
                skill, _, weight = parts
                skills.append((skill, int(weight)))

    return skills


# DOMAINS
ALL_DOMAINS = {
    "Data Analyst": "data/data_analyst.csv",
    "Software Developer": "data/software_dev.csv",
    "Web Developer": "data/web_dev.csv",
    "Business Analyst": "data/business_analyst.csv",
    "Sales": "data/sales.csv",
    "AI Developer": "data/ai_developer.csv",
    "Testing": "data/testing.csv"
}


# ✅DOMAIN SELECT
def choose_domain():
    while True:
        print("\nChoose Domain:")
        for i, key in enumerate(ALL_DOMAINS.keys(), start=1):
            print(f"{i}. {key}")

        choice = input("Enter choice: ").strip()
        domain_list = list(ALL_DOMAINS.items())

        if choice.isdigit() and 1 <= int(choice) <= len(domain_list):
            return domain_list[int(choice) - 1]

        print("❌ Invalid choice. Try again.")


# 💯FULL PIE
def plot_full_pie(skills, result, data, name):

    matched_weight = 0
    missing_weight = 0

    for skill, weight in skills:
        if skill in result["found"]:
            matched_weight += weight
        else:
            missing_weight += weight

    repetition_count = sum([v["count"] for v in result["repetition"].values()])
    total_words = len(data.split())

    other = max(total_words - repetition_count, 1)

    labels = ["Matched", "Missing", "Repetition", "Other"]
    sizes = [matched_weight, missing_weight, repetition_count, other]

    plt.figure()
    plt.pie(sizes, labels=labels, autopct='%1.1f%%')
    plt.title(f"{name} - Resume Analysis")
    plt.show()

# 🖨️PRINT RESULT
def print_result(name, result, domain):

    print("\n----------------------------")
    print(f"Candidate: {name}")
    print(f"📌 Domain: {domain}")

    print(f"\n📊 Score: {result['score']}")
    print(f"📌 Status: {result['status']}")

    print("\n✔ Matched Skills:")
    for s in result["found"]:
        print("-", s)

    print("\n❌ Missing Skills:")
    for s in result["missing"]:
        print("-", s)

    print("\n📈 Repetition:")
    if result["repetition"]:
        for w, info in result["repetition"].items():
            print(f"- {w} ({info['count']} times)")
    else:
        print("No repetition")


# 📁SINGLE
def single_resume():

    domain_name, csv_file = choose_domain()
    skills = load_skills(csv_file)

    path = input("\nEnter resume path: ").strip().strip('"')

    if not os.path.isfile(path):
        print("❌ Invalid file")
        return

    data = read_pdf(path)

    if not data.strip():
        print("❌ Empty file")
        return

    name = extract_name(data)
    result = analyze_resume(data, skills)

    print("\n===== SINGLE RESUME =====")
    print_result(name, result, domain_name)

    plot_full_pie(skills, result, data, name)


# 📂FOLDER
def folder_resume():

    folder = input("\nEnter folder path: ").strip().strip('"')

    if not os.path.isdir(folder):
        print("❌ Invalid folder")
        return

    print("\n===== FOLDER ANALYSIS =====")

    for file in os.listdir(folder):

        if file.endswith(".pdf"):

            print(f"\nChecking: {file}")

            full_path = os.path.join(folder, file)
            data = read_pdf(full_path)

            if not data.strip():
                continue

            name = extract_name(data)

            best_domain = None
            best_score = 0
            best_result = None
            best_skills = None

            for domain, csv_file in ALL_DOMAINS.items():

                if not os.path.exists(csv_file):
                    continue

                skills = load_skills(csv_file)
                result = analyze_resume(data, skills)

                if result["score"] > best_score:
                    best_score = result["score"]
                    best_domain = domain
                    best_result = result
                    best_skills = skills

            print_result(name, best_result, best_domain)
            plot_full_pie(best_skills, best_result, data, name)


# MAIN
def main():

    while True:

        print("\n==============================")
        print("1. Single Resume")
        print("2. Folder Resume")
        print("3. Exit")

        ch = input("Enter option: ")

        if ch == "1":
            single_resume()
        elif ch == "2":
            folder_resume()
        elif ch == "3":
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()