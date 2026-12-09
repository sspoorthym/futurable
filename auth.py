"""Authentication helpers with bcrypt password hashing."""
import bcrypt, streamlit as st
from database import create_user, get_user_by_email

def hash_pw(pw:str)->str:
    return bcrypt.hashpw(pw.encode(), bcrypt.gensalt()).decode()
def verify_pw(pw:str, hashed:str)->bool:
    try: return bcrypt.checkpw(pw.encode(), hashed.encode())
    except Exception: return False

def login(email, password):
    u = get_user_by_email(email)
    if not u: return None, "No account with that email."
    if not verify_pw(password, u["password"]): return None, "Incorrect password."
    return dict(u), None

def register(name, email, password, role):
    if get_user_by_email(email): return None, "Email already registered."
    uid = create_user(name, email, hash_pw(password), role)
    return uid, None

def logout():
    for k in ["user","stage","chat"]:
        if k in st.session_state: del st.session_state[k]

def require_login():
    if "user" not in st.session_state:
        st.warning("Please login to access this page.")
        st.stop()
