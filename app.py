import streamlit as st
import json
from PIL import Image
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


def ask_ai(syllabus, question):
    prompt = f"""
You are an Electronics and Communication Engineering assistant.

Rules:
- Answer only from the given syllabus.
- Keep the answer concise.
- Use bullet points where appropriate.
- Do not include links or unrelated information.

Syllabus:
{syllabus}


QUESTION:
{question}
"""
    response = subprocess.run(
    [
        "ollama",
        "run",
        MODEL_NAME,
        "--verbose"
    ],
    input=prompt.encode("utf-8"),
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE
)
    return response.stdout.decode("utf-8")


# ---------------- UI ----------------

st.set_page_config(page_title="ECE AI Chatbot", layout="wide")
# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []
# Theme State
if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False

# Logo
logo = Image.open("assets/logo.png")

col1, col2 = st.columns([1, 7])

with col1:
    st.image(logo, width=120)

with col2:
    st.markdown(
        """
        <h1 style="margin-bottom:0;">🎓 ECE AI Assistant</h1>
        <p style="color:gray; margin-top:0;">
        Marri Laxman Reddy Institute of Technology and Management
        </p>
        """,
        unsafe_allow_html=True,
    )

st.markdown("---")
# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Theme state
if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False

# Sidebar
with st.sidebar:
    st.header("⚙ Settings")

    st.session_state.dark_mode = st.toggle(
        "🌙 Dark Mode",
        value=st.session_state.dark_mode
    )

branch = st.selectbox(
    "Select Branch",
    ["ECE"]
)
if st.session_state.dark_mode:

    st.markdown("""
    <style>
    .stApp{
        background:#0E1117;
        color:white;
    }
    </style>
    """, unsafe_allow_html=True)

else:

    st.markdown("""
    <style>
    .stApp{
        background:white;
    }
    </style>
    """, unsafe_allow_html=True)

subject = st.selectbox(
    "Select Subject",
    [
        "VLSI Design",
        "Microprocessors & Microcontrollers",
        "Digital Signal Processing (DSP)",
        "Signals and Systems",
        "Wireless Communication"
    ]
)

question = st.text_area(
    "Ask your question",
    placeholder="Example: Explain the architecture of the 8051 microcontroller."
)

if st.button("🤖 Ask AI", use_container_width=True):
    if question.strip() == "":
        st.warning("Please enter a question.")
    else:
        subject_data = find_subject(branch, subject)

        if subject_data:
            # Handle image-related questions politely
            if any(word in question.lower() for word in ["image", "images", "diagram", "picture"]):
                st.info(
                    "Currently, this chatbot provides syllabus-based textual explanations only. "
                    "Image and diagram support can be added as a future enhancement."
                )
            else:
                with st.spinner("⚡ Generating answer..."):
                    answer = ask_ai(
                        subject_data["syllabus"],
                        question
                    )

                # Save conversation
                st.session_state.messages.append(
                    {
                        "question": question,
                        "answer": answer
                    }
                )
                st.markdown("---")
                st.subheader("💬 Chat History")

                for chat in st.session_state.messages:
                    st.markdown(f"### 👤 You")
                    st.write(chat["question"])

                    st.markdown("### 🎓 Assistant")
                    st.write(chat["answer"])

                    st.markdown("---")

                st.markdown("### 📘 Recommended Learning Resource")
                st.markdown(
                    f"[Open the YouTube course]({subject_data['youtube']})"
                )
        else:
            st.error("Subject not found. Please select a valid subject.")
