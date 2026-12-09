"""SQLite database layer for FutureAble AI."""
import sqlite3, os, json
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), "database", "futureable.db")

def _conn():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    c = sqlite3.connect(DB_PATH, check_same_thread=False)
    c.row_factory = sqlite3.Row
    return c

def init_db():
    con = _conn(); cur = con.cursor()
    cur.executescript("""
    CREATE TABLE IF NOT EXISTS users(
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      name TEXT, email TEXT UNIQUE, password TEXT,
      role TEXT, created_at TEXT
    );
    CREATE TABLE IF NOT EXISTS students(
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      user_id INTEGER UNIQUE, age INTEGER, disability TEXT,
      education_stage TEXT, state TEXT, income TEXT, gender TEXT,
      interests TEXT, strengths TEXT, goal TEXT,
      profile_completion INTEGER DEFAULT 20
    );
    CREATE TABLE IF NOT EXISTS skills(
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      user_id INTEGER, name TEXT, level INTEGER
    );
    CREATE TABLE IF NOT EXISTS projects(
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      user_id INTEGER, title TEXT, description TEXT
    );
    CREATE TABLE IF NOT EXISTS achievements(
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      user_id INTEGER, title TEXT, year TEXT
    );
    CREATE TABLE IF NOT EXISTS chat_history(
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      user_id INTEGER, role TEXT, content TEXT, ts TEXT
    );
    CREATE TABLE IF NOT EXISTS roadmaps(
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      user_id INTEGER, career TEXT, content TEXT, ts TEXT
    );
    CREATE TABLE IF NOT EXISTS scholarships(
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      name TEXT, state TEXT, min_age INTEGER, max_age INTEGER,
      disability TEXT, education TEXT, benefit TEXT, link TEXT
    );
    CREATE TABLE IF NOT EXISTS schemes(
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      name TEXT, agency TEXT, min_age INTEGER, max_age INTEGER,
      disability TEXT, summary TEXT, link TEXT
    );
    CREATE TABLE IF NOT EXISTS jobs(
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      title TEXT, company TEXT, location TEXT, type TEXT,
      tags TEXT, link TEXT
    );
    CREATE TABLE IF NOT EXISTS ngos(
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      name TEXT, city TEXT, focus TEXT, contact TEXT
    );
    CREATE TABLE IF NOT EXISTS applications(
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      user_id INTEGER, target TEXT, status TEXT, ts TEXT
    );
    """)
    con.commit()
    seed(cur); con.commit(); con.close()

def seed(cur):
    cur.execute("SELECT COUNT(*) c FROM scholarships")
    if cur.fetchone()["c"] > 0: return
    scholarships = [
        ("National Scholarship for Persons with Disabilities (Pre-Matric)", "All India", 6, 15, "Any", "1st-10th", "Up to ₹500/month + book grant", "https://scholarships.gov.in"),
        ("Post-Matric Scholarship for Students with Disabilities", "All India", 15, 35, "Any", "11th-PG", "Tuition + maintenance allowance", "https://scholarships.gov.in"),
        ("Top Class Education Scholarship (PwD)", "All India", 17, 30, "Any", "UG/PG", "Full tuition at top institutes", "https://disabilityaffairs.gov.in"),
        ("National Overseas Scholarship (PwD)", "All India", 18, 35, "Any", "PG/PhD", "Overseas tuition + stipend", "https://disabilityaffairs.gov.in"),
        ("Karnataka Vidyasiri Scholarship (PwD)", "Karnataka", 6, 25, "Any", "Any", "Hostel + tuition support", "https://ssp.karnataka.gov.in"),
    ]
    cur.executemany("INSERT INTO scholarships(name,state,min_age,max_age,disability,education,benefit,link) VALUES (?,?,?,?,?,?,?,?)", scholarships)
    schemes = [
        ("ADIP Scheme – Assistive Devices", "DEPwD, GoI", 0, 99, "Any", "Free / subsidised assistive aids and devices", "https://disabilityaffairs.gov.in"),
        ("DDRS – Early Intervention", "DEPwD", 0, 6, "Any", "Early intervention & therapy support for children", "https://disabilityaffairs.gov.in"),
        ("Sugamya Bharat Abhiyan", "GoI", 0, 99, "Any", "Accessibility in public spaces & digital services", "https://accessibleindia.gov.in"),
        ("National Career Service – PwD", "Min. of Labour", 14, 60, "Any", "Inclusive job matching + counselling", "https://www.ncs.gov.in"),
        ("Stand-Up India (PwD)", "SIDBI", 18, 65, "Any", "Loans ₹10L–₹1Cr for entrepreneurship", "https://standupmitra.in"),
        ("PMKVY – Skill India (PwD)", "NSDC", 15, 45, "Any", "Free short-term skilling + certification", "https://www.pmkvyofficial.org"),
    ]
    cur.executemany("INSERT INTO schemes(name,agency,min_age,max_age,disability,summary,link) VALUES (?,?,?,?,?,?,?)", schemes)
    jobs = [
        ("Data Analyst (Inclusive Hiring)", "TCS", "Remote", "Full-time", "data,sql,python", "https://careers.tcs.com"),
        ("Customer Support Associate", "Amazon", "Bengaluru", "Full-time", "communication,crm", "https://amazon.jobs"),
        ("UI/UX Intern", "Infosys", "Remote", "Internship", "design,figma", "https://infosys.com/careers"),
        ("Content Writer", "Freelance", "Remote", "Freelance", "writing,seo", "https://upwork.com"),
        ("QA Tester (PwD friendly)", "Wipro", "Hybrid", "Full-time", "testing,automation", "https://careers.wipro.com"),
    ]
    cur.executemany("INSERT INTO jobs(title,company,location,type,tags,link) VALUES (?,?,?,?,?,?)", jobs)
    ngos = [
        ("Enable India", "Bengaluru", "Employment & training for PwD", "info@enableindia.org"),
        ("Sense International India", "Ahmedabad", "Deafblind support", "contact@senseintindia.org"),
        ("Action for Ability Development (AADI)", "New Delhi", "Therapy & inclusive ed", "aadi@aadi-india.org"),
        ("Vidya Sagar", "Chennai", "Cerebral palsy & multiple disabilities", "info@vidyasagar.co.in"),
    ]
    cur.executemany("INSERT INTO ngos(name,city,focus,contact) VALUES (?,?,?,?)", ngos)

# ---------- Users ----------
def create_user(name, email, pw_hash, role):
    con=_conn(); cur=con.cursor()
    cur.execute("INSERT INTO users(name,email,password,role,created_at) VALUES (?,?,?,?,?)",
                (name,email,pw_hash,role,datetime.utcnow().isoformat()))
    con.commit(); uid=cur.lastrowid; con.close(); return uid

def get_user_by_email(email):
    con=_conn(); row=con.execute("SELECT * FROM users WHERE email=?", (email,)).fetchone(); con.close(); return row

def all_users():
    con=_conn(); rows=con.execute("SELECT id,name,email,role,created_at FROM users").fetchall(); con.close(); return rows

# ---------- Student profile ----------
def upsert_student(user_id, **fields):
    con=_conn(); cur=con.cursor()
    row=cur.execute("SELECT id FROM students WHERE user_id=?", (user_id,)).fetchone()
    if row:
        keys=",".join(f"{k}=?" for k in fields); vals=list(fields.values())+[user_id]
        cur.execute(f"UPDATE students SET {keys} WHERE user_id=?", vals)
    else:
        cols=",".join(["user_id"]+list(fields.keys()))
        qs=",".join(["?"]*(1+len(fields)))
        cur.execute(f"INSERT INTO students({cols}) VALUES ({qs})", [user_id]+list(fields.values()))
    con.commit(); con.close()

def get_student(user_id):
    con=_conn(); row=con.execute("SELECT * FROM students WHERE user_id=?", (user_id,)).fetchone(); con.close(); return row

# ---------- Lists ----------
def add_skill(uid,name,level):
    con=_conn(); con.execute("INSERT INTO skills(user_id,name,level) VALUES (?,?,?)",(uid,name,level)); con.commit(); con.close()
def list_skills(uid):
    con=_conn(); r=con.execute("SELECT * FROM skills WHERE user_id=?", (uid,)).fetchall(); con.close(); return r
def add_project(uid,t,d):
    con=_conn(); con.execute("INSERT INTO projects(user_id,title,description) VALUES (?,?,?)",(uid,t,d)); con.commit(); con.close()
def list_projects(uid):
    con=_conn(); r=con.execute("SELECT * FROM projects WHERE user_id=?", (uid,)).fetchall(); con.close(); return r
def add_achievement(uid,t,y):
    con=_conn(); con.execute("INSERT INTO achievements(user_id,title,year) VALUES (?,?,?)",(uid,t,y)); con.commit(); con.close()
def list_achievements(uid):
    con=_conn(); r=con.execute("SELECT * FROM achievements WHERE user_id=?", (uid,)).fetchall(); con.close(); return r

# ---------- Chat ----------
def save_message(uid,role,content):
    con=_conn(); con.execute("INSERT INTO chat_history(user_id,role,content,ts) VALUES (?,?,?,?)",(uid,role,content,datetime.utcnow().isoformat())); con.commit(); con.close()
def get_chat(uid):
    con=_conn(); r=con.execute("SELECT * FROM chat_history WHERE user_id=? ORDER BY id", (uid,)).fetchall(); con.close(); return r
def clear_chat(uid):
    con=_conn(); con.execute("DELETE FROM chat_history WHERE user_id=?", (uid,)); con.commit(); con.close()

# ---------- Roadmaps ----------
def save_roadmap(uid,career,content):
    con=_conn(); con.execute("INSERT INTO roadmaps(user_id,career,content,ts) VALUES (?,?,?,?)",(uid,career,content,datetime.utcnow().isoformat())); con.commit(); con.close()

# ---------- Catalog ----------
def match_scholarships(age, state=None, disability=None, education=None):
    con=_conn()
    q="SELECT * FROM scholarships WHERE (min_age<=? AND max_age>=?)"
    p=[age,age]
    if state and state!="All": q+=" AND (state=? OR state='All India')"; p.append(state)
    if disability and disability!="Any": q+=" AND (disability=? OR disability='Any')"; p.append(disability)
    rows=con.execute(q,p).fetchall(); con.close(); return rows

def match_schemes(age, disability=None):
    con=_conn()
    q="SELECT * FROM schemes WHERE min_age<=? AND max_age>=?"; p=[age,age]
    if disability and disability!="Any": q+=" AND (disability=? OR disability='Any')"; p.append(disability)
    rows=con.execute(q,p).fetchall(); con.close(); return rows

def list_jobs(): con=_conn(); r=con.execute("SELECT * FROM jobs").fetchall(); con.close(); return r
def list_ngos(): con=_conn(); r=con.execute("SELECT * FROM ngos").fetchall(); con.close(); return r
