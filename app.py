import os
import streamlit as st

from dotenv import load_dotenv
from google import genai


# ==========================================
# 1. APPLICATION CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Smart Assistant",
    page_icon="🤖",
    layout="wide"
)

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = "gemini-3.8-flash"


# ==========================================
# 2. INITIALIZE GEMINI CLIENT
# ==========================================

@st.cache_resource
def initialize_ai():

    if not API_KEY:
        return None

    return genai.Client(api_key=API_KEY)


client = initialize_ai()


# ==========================================
# 3. APPLICATION HEADER
# ==========================================

st.title("🤖 AI Smart Assistant")

st.markdown(
    """
    ### Your Personal AI Assistant

    An AI-powered application designed to improve
    coding, research, learning and productivity.
    """
)

st.divider()


# ==========================================
# 4. CHECK API CONNECTION
# ==========================================

if client is None:

    st.error(
        "Gemini API key not found. "
        "Please configure your .env file."
    )

    st.stop()


# ==========================================
# 5. AI RESPONSE FUNCTION
# ==========================================

def generate_response(prompt):

    try:

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        return response.text or "No response generated."

    except Exception as error:

        return f"Something went wrong: {error}"


# ==========================================
# 6. SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("🚀 Navigation")

menu = st.sidebar.radio(
    "Select a Feature",
    [
        "AI Chat Assistant",
        "Code Assistant",
        "Research Assistant",
        "Text Summarizer",
        "Productivity Planner",
        "Study Assistant"
    ]
)


# ==========================================
# 7. AI CHAT ASSISTANT
# ==========================================

if menu == "AI Chat Assistant":

    st.header("💬 AI Chat Assistant")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    for message in st.session_state.chat_history:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_input = st.chat_input(
        "Ask me anything..."
    )

    if user_input:

        st.session_state.chat_history.append(
            {
                "role": "user",
                "content": user_input
            }
        )

        with st.chat_message("user"):
            st.markdown(user_input)

        prompt = f"""
        You are a helpful AI assistant.

        Answer clearly and accurately.

        User Question:
        {user_input}
        """

        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):

                answer = generate_response(prompt)

                st.markdown(answer)

        st.session_state.chat_history.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

    if st.button("Clear Chat"):
        st.session_state.chat_history = []
        st.rerun()


# ==========================================
# 8. CODE ASSISTANT
# ==========================================

elif menu == "Code Assistant":

    st.header("💻 AI Code Assistant")

    operation = st.selectbox(
        "Choose an operation",
        [
            "Generate Code",
            "Explain Code",
            "Debug Code",
            "Optimize Code"
        ]
    )

    language = st.selectbox(
        "Programming Language",
        [
            "Python",
            "Java",
            "C",
            "C++",
            "JavaScript"
        ]
    )

    code_input = st.text_area(
        "Enter your code or programming requirement",
        height=200
    )

    if st.button("Generate Result"):

        if code_input.strip():

            prompt = f"""
            Act as an experienced software developer.

            Task: {operation}

            Programming Language: {language}

            User Input:
            {code_input}

            Provide a clear explanation and
            properly formatted code where applicable.
            """

            with st.spinner("Processing your request..."):

                result = generate_response(prompt)

                st.subheader("AI Result")

                st.markdown(result)

        else:
            st.warning("Please enter your input.")


# ==========================================
# 9. RESEARCH ASSISTANT
# ==========================================

elif menu == "Research Assistant":

    st.header("🔍 AI Research Assistant")

    topic = st.text_input(
        "Enter your research topic"
    )

    research_type = st.selectbox(
        "Research Format",
        [
            "Detailed Explanation",
            "Advantages and Disadvantages",
            "Key Findings",
            "Beginner Friendly Overview",
            "Technical Analysis"
        ]
    )

    if st.button("Start Research"):

        if topic.strip():

            prompt = f"""
            Act as a research assistant.

            Research Topic: {topic}

            Research Format: {research_type}

            Provide:
            1. Introduction
            2. Important concepts
            3. Detailed explanation
            4. Real-world applications
            5. Conclusion

            Use clear headings and bullet points.
            Do not invent sources or citations.
            """

            with st.spinner("Researching..."):

                result = generate_response(prompt)

                st.markdown(result)

        else:
            st.warning("Enter a research topic.")


# ==========================================
# 10. TEXT SUMMARIZER
# ==========================================

elif menu == "Text Summarizer":

    st.header("📝 AI Text Summarizer")

    text_input = st.text_area(
        "Paste your text here",
        height=250
    )

    summary_length = st.selectbox(
        "Summary Length",
        [
            "Short",
            "Medium",
            "Detailed"
        ]
    )

    if st.button("Summarize Text"):

        if text_input.strip():

            prompt = f"""
            Summarize the following text.

            Summary Length: {summary_length}

            Include:
            - Main ideas
            - Important points
            - Key information

            Text:
            {text_input}
            """

            with st.spinner("Summarizing..."):

                result = generate_response(prompt)

                st.subheader("Summary")

                st.markdown(result)

        else:
            st.warning("Please paste some text.")


# ==========================================
# 11. PRODUCTIVITY PLANNER
# ==========================================

elif menu == "Productivity Planner":

    st.header("📅 AI Productivity Planner")

    goal = st.text_input(
        "What is your main goal?"
    )

    hours = st.number_input(
        "Available hours per day",
        min_value=1,
        max_value=24,
        value=5
    )

    priority = st.selectbox(
        "Priority",
        [
            "High",
            "Medium",
            "Low"
        ]
    )

    if st.button("Create My Plan"):

        if goal.strip():

            prompt = f"""
            Act as a professional productivity coach.

            Main Goal: {goal}

            Available Time: {hours} hours

            Priority: {priority}

            Create a practical daily schedule.

            Include:
            1. Task name
            2. Time allocation
            3. Priority
            4. Expected outcome
            5. Productivity tips
            """

            with st.spinner("Creating your schedule..."):

                result = generate_response(prompt)

                st.subheader("Your Daily Plan")

                st.markdown(result)

        else:
            st.warning("Please enter your goal.")


# ==========================================
# 12. STUDY ASSISTANT
# ==========================================

elif menu == "Study Assistant":

    st.header("📚 AI Study Assistant")

    subject = st.text_input(
        "Enter your subject"
    )

    question = st.text_area(
        "What do you want to learn?"
    )

    difficulty = st.selectbox(
        "Explanation Level",
        [
            "Beginner",
            "Intermediate",
            "Advanced"
        ]
    )

    if st.button("Explain Concept"):

        if subject.strip() and question.strip():

            prompt = f"""
            Act as an experienced teacher.

            Subject: {subject}

            Topic: {question}

            Student Level: {difficulty}

            Explain the concept using:

            1. Simple definition
            2. Detailed explanation
            3. Practical example
            4. Real-world application
            5. Important points for exams

            Use easy-to-understand language.
            """

            with st.spinner("Preparing explanation..."):

                result = generate_response(prompt)

                st.subheader("Learning Material")

                st.markdown(result)

        else:
            st.warning("Enter both subject and topic.")


# ==========================================
# 13. APPLICATION FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div style="text-align:center">

    <h4>AI Smart Assistant</h4>

    Built with Python, Streamlit and Google Gemini AI.

    Developed as an AI & Python learning project.

    </div>
    """,
    unsafe_allow_html=True
)