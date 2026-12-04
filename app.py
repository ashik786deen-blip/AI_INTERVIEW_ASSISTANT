import streamlit as st
from groq import Groq


st.set_page_config(
    page_title="AI Interview Preparation",
    page_icon="🤖",
    layout="centered"
)


st.title("🤖 AI INTERVIEW ASSISTANT")
st.caption("Developed by Ahamed Ashik Deen")

job_role = st.selectbox(
    "Select Your Job Role",
    [
        "Python Developer",
        "Java Developer",
        "Data Analyst",
        "Machine Learning Engineer",
        "Full Stack Developer"
    ]
)


experience = st.selectbox(
    "Select Your Experience Level",
    [
        "Beginner",
        "Intermediate",
        "Advanced"
    ]
)


with st.sidebar:

    with st.expander("👤 My Profile", expanded=False):

        st.write("Name: Ahamed Ashik Deen")
        st.write("Age: 19")
        st.write("College: Sethu Institute of Technology")
        st.write("Department: Artificial Intelligence and Data Science")
        st.write("Year: 3rd Year")

        st.write("### About Me")

        st.write("""
        Hello! I am Ahamed Ashik Deen.
        I am pursuing B.Tech Artificial Intelligence
        and Data Science at Sethu Institute of Technology.

        I am interested in Python, Machine Learning
        and Artificial Intelligence.
        """)

    
    with st.expander("📌 About Project", expanded=False):

        st.write("### AI Interview Preparation Assistant")

        st.write("""
        This application helps students prepare for
        technical interviews.

        It generates interview questions based on
        the selected job role and experience level.

        It uses Groq AI models to generate
        intelligent interview questions.
        """)


st.sidebar.subheader("🤖 Choose AI Model")

selected_model = st.sidebar.radio(
    "Select Model",
    [
        "GPT-OSS",
        "QWEN"
    ]
)

#
model_options = {
    "GPT-OSS": "openai/gpt-oss-120b",
    "QWEN": "qwen/qwen3-32b"
}


if st.button("Generate Interview Questions 🚀"):

    
    with st.spinner("Generating Interview Questions..."):

        try:
            
            api_key = st.secrets["GROQ_API_KEY"]
            client = Groq(api_key=api_key)

            
            prompt = f"""
            Generate 5 technical interview questions
            for the following details.

            Job Role: {job_role}
            Experience Level: {experience}

            Questions should be relevant to the selected
            job role and experience level.

            Number the questions from 1 to 5.
            """

            
            response = client.chat.completions.create(

                model=model_options[selected_model],

                messages=[
                    {
                        "role": "system",
                        "content": """
                        You are an experienced technical
                        interviewer who helps students
                        prepare for job interviews.
                        """
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],

                temperature=0.7
            )

            
            result = response.choices[0].message.content

            st.success("Questions Generated Successfully!")

            st.subheader("📝 Your Interview Questions")

            st.write(result)

        except Exception as error:

            st.error(f"Something went wrong: {error}")
