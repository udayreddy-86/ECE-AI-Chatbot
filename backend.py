import json
import subprocess

DATA_FILE = "data.json"
MODEL_NAME = "phi3"


def load_data():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def find_subject(branch, subject):
    data = load_data()
    for item in data:
        if item["branch"].lower() == branch.lower() and item["subject"].lower() == subject.lower():
            return item
    return None


def ask_ai(syllabus, question, youtube):
    prompt = f"""
You are an academic assistant for B.Tech ECE students.
Answer strictly based on the syllabus provided.

SYLLABUS:
{syllabus}

QUESTION:
{question}

At the end, suggest this YouTube course:
{youtube}
"""

    response = subprocess.run(
        ["ollama", "run", MODEL_NAME],
        input=prompt.encode("utf-8"),
        stdout=subprocess.PIPE
    )

    return response.stdout.decode("utf-8")


if __name__ == "__main__":
    branch = input("Enter Branch (ECE): ")
    subject = input("Enter Subject Name: ")
    question = input("Enter Your Question: ")

    subject_data = find_subject(branch, subject)

    if subject_data:
        answer = ask_ai(
            subject_data["syllabus"],
            question,
            subject_data["youtube"]
        )
        print("\n----- AI RESPONSE -----\n")
        print(answer)
    else:
        print("Subject not found. Please check the subject name.")
