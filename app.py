
import streamlit as st
from streamlit_option_menu import option_menu

st.set_page_config(
    page_title="Karim Maher Portfolio",
    layout="wide",
    initial_sidebar_state="collapsed"
)

with open("assets/css/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

selected = option_menu(
    menu_title=None,
    options=["Home", "Projects", "Certificates", "AI Assistant", "Contact"],
    icons=["house", "kanban", "award", "robot", "telephone"],
    orientation="horizontal"
)

if selected == "Home":
    col1, col2 = st.columns([1,2])

    with col1:
        st.markdown('''
        <div class="profile-wrapper">
            <img src="https://i.imgur.com/8RKXAIV.png" class="profile-img">
        </div>
        ''', unsafe_allow_html=True)

    with col2:
        st.markdown('''
        <div class="hero-text">
            <h1>Karim Maher</h1>
            <h2>Data Analyst & BI Developer</h2>
            <p>
            Passionate about dashboards, analytics,
            AI applications and modern data solutions.
            </p>
        </div>
        ''', unsafe_allow_html=True)

        st.button("View Projects")
        st.button("Contact Me")

if selected == "Projects":
    tabs = st.tabs([
        "Dashboard Projects",
        "Videos Showcase",
        "Streamlit Applications",
        "Notebooks"
    ])

    with tabs[0]:
        st.markdown("## Dashboard Projects")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown('''
            <div class="project-card">
                <h3>Sales Dashboard</h3>
                <p>Interactive Power BI dashboard.</p>
            </div>
            ''', unsafe_allow_html=True)

        with col2:
            st.markdown('''
            <div class="project-card">
                <h3>Gaming Analytics</h3>
                <p>Excel analytics dashboard.</p>
            </div>
            ''', unsafe_allow_html=True)

if selected == "Certificates":
    st.markdown("## Certificates")

if selected == "AI Assistant":
    st.markdown("## AI Assistant")

    question = st.text_input("Ask about Karim")

    if question:
        st.markdown('''
        <div class="chat-box">
        Karim Maher is a Data Analyst skilled in:
        Python, SQL, Power BI, Tableau,
        Streamlit and R.
        </div>
        ''', unsafe_allow_html=True)

if selected == "Contact":
    st.markdown('''
    <div class="contact-box">

    📧 karimmaher140@gmail.com

    📞 01063872784

    🔗 <a href="https://www.linkedin.com/in/karim-maher-247a61385">LinkedIn</a>

    💻 <a href="https://github.com/kehxjdb">GitHub</a>

    </div>
    ''', unsafe_allow_html=True)
