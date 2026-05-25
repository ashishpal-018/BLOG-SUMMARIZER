import streamlit as st
from LLM import summarize_blog   # import your function from main.py


st.set_page_config(
    page_title="AI Blog Summarizer",
    page_icon="📰",
    layout="centered"
)


st.markdown("""
<style>
.main {
    background-color: #0E1117;
}

.stTextInput > div > div > input {
    border-radius: 10px;
    padding: 10px;
}

.stButton button {
    width: 100%;
    border-radius: 10px;
    height: 50px;
    font-size: 18px;
    font-weight: bold;
}

.summary-box {
    background-color: #1E1E1E;
    padding: 20px;
    border-radius: 10px;
    margin-top: 20px;
}
</style>
""", unsafe_allow_html=True)



st.title("📰 AI Blog Summarizer")
st.write(
    "Paste a blog URL below and generate an AI-powered summary using CrewAI Agents."
)


blog_url = st.text_input(
    "Enter Blog URL",
    placeholder="https://example.com/blog"
)

if st.button("Generate Summary"):

    if blog_url.strip() == "":
        st.warning(" Please enter a valid blog URL.")
    
    else:
        with st.spinner(" Scraping and summarizing the blog..."):

            try:
                summary = summarize_blog(blog_url)

                st.success(" Summary Generated Successfully!")

                st.markdown("##  Blog Summary")

                st.markdown(
                    f"""
                    <div class="summary-box">
                    {summary}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            except Exception as e:
                st.error(f" Error: {str(e)}")


st.markdown("---")
st.caption("Built with  using Streamlit + CrewAI + Ollama")