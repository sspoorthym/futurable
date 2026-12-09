"""FutureAble AI — main Streamlit entry."""
import streamlit as st
from streamlit_option_menu import option_menu
from styles import inject
from database import init_db
from auth import login, register, logout
from emails_utils import send_registration_email

print("IMPORT SUCCESS")
from app_pages import (
    home,
    student_dashboard,
    parent_dashboard,
    ai_advisor,
    roadmap,
    career_intelligence,
    job_readiness,
    scholarships,
    ngos,
    resume_builder,
    mock_interview,
    wellness,
    admin
)

st.set_page_config(page_title="FutureAble AI", page_icon="✨", layout="wide", initial_sidebar_state="expanded")
inject(); init_db()

PAGES = [
    (" Home", home.render, "public"),
    (" Student Dashboard", student_dashboard.render, "Student"),
    (" Parent Dashboard", parent_dashboard.render, "Parent"),
    (" AI Career Advisor", ai_advisor.render, "auth"),
    (" Career Roadmap", roadmap.render, "auth"),
    ("Career Intelligence Hub", career_intelligence.render, "auth"),
    ("AI Job Readiness", job_readiness.render, "auth"),
    ("Scholarships & Schemes", scholarships.render, "auth"),
    (" NGOs & Training", ngos.render, "auth"),
    (" AI Resume Builder", resume_builder.render, "auth"),
    (" AI Mock Interview", mock_interview.render, "auth"),
    (" Mental Wellness", wellness.render, "auth"),
    (" Admin Dashboard", admin.render, "Admin"),
]

def auth_panel():
    st.sidebar.markdown("### 🔐 Sign in")
    tabs = st.sidebar.tabs(["Login","Register","Forgot"])
    with tabs[0]:
        e = st.text_input("Email", key="li_e"); p = st.text_input("Password", type="password", key="li_p")
        if st.button("Login", key="li_b"):
            u,err = login(e,p)
            if err: st.error(err)
            else: st.session_state.user = u; st.toast(f"Welcome {u['name']}"); st.rerun()
    with tabs[1]:
        n = st.text_input("Name", key="rg_n"); e = st.text_input("Email", key="rg_e")
        p = st.text_input("Password", type="password", key="rg_p")
        r = st.selectbox("Role",["Student","Parent","NGO","Employer","Admin"], key="rg_r")
        if st.button("Create account", key="rg_b"):
            uid,err = register(n,e,p,r)
            if err:
                st.error(err)
            else:
                st.success("Account created — please log in.")
                st.toast("Registered ✅")
                # 📧 Send welcome / registration email
                with st.spinner("Sending welcome email…"):
                    ok, msg = send_registration_email(n, e, r)
                if ok:
                    st.info(f"📧 A welcome email has been sent to **{e}**.")
                else:
                    st.warning(f"Account created, but email could not be sent. ({msg})")
    with tabs[2]:
        st.caption("Demo: enter your email and a new password to reset.")
        e = st.text_input("Email", key="fp_e"); np_=st.text_input("New password", type="password", key="fp_p")
        if st.button("Reset", key="fp_b"):
            from auth import hash_pw; from database import get_user_by_email, _conn
            u = get_user_by_email(e)
            if not u: st.error("No such user")
            else:
                con=_conn(); con.execute("UPDATE users SET password=? WHERE id=?", (hash_pw(np_), u["id"])); con.commit(); con.close()
                st.success("Password updated.")

def sidebar_nav():
    st.sidebar.markdown("<h2 class='fa-grad-text' style='margin-bottom:0'>FutureAble AI</h2>", unsafe_allow_html=True)
    st.sidebar.caption("Career intelligence for every ability")
    if "user" in st.session_state:
        u = st.session_state.user
        st.sidebar.markdown(f"""
<div style="background:white;border-radius:24px;padding:20px;margin-bottom:15px;
box-shadow:0 10px 25px rgba(0,0,0,0.08);text-align:center;">
<img src="https://cdn-icons-png.flaticon.com/512/3135/3135715.png" width="70"
style="border-radius:50%;margin-bottom:10px;">
<h3 style="margin:0;color:#0F172A;">{u['name']}</h3>
<p style="margin:5px 0;color:#64748B;font-size:14px;">{u['role']}</p>
<p style="margin:0;font-size:12px;color:#94A3B8;">{u['email']}</p>
</div>
""", unsafe_allow_html=True)
    if st.sidebar.button("🚪 Logout"): logout(); st.rerun()
    st.sidebar.markdown("---")
    options = []
    for label, _, gate in PAGES:
        if gate == "public": options.append(label)
        elif gate == "auth" and "user" in st.session_state: options.append(label)
        elif "user" in st.session_state and st.session_state.user["role"] in (gate, "Admin"): options.append(label)
    with st.sidebar:
        choice = option_menu(
            menu_title=None,
            options=options,
            icons=[
                "house-fill","person-fill","bullseye","robot","graph-up-arrow","map",
                "mortarboard-fill","briefcase-fill","building","file-earmark-person-fill",
                "mic-fill","heart-fill"
            ][:len(options)],
            default_index=0,
        )
    st.sidebar.markdown("---"); auth_panel()
    return choice

def main():
    choice = sidebar_nav()
    for label, fn, _ in PAGES:
        if label == choice: fn(); return

if __name__ == "__main__":
    main()
