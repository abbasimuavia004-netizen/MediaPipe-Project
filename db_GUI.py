import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import math, random, csv, os, re
from datetime import datetime

SECONDARY = "#0f172a"
WHITE     = "#ffffff"
C_BLUE    = "#3b82f6"
C_TEAL    = "#14b8a6"
C_GREEN   = "#22c55e"
C_YELLOW  = "#eab308"
C_ORANGE  = "#f97316"
C_RED     = "#ef4444"
C_PURPLE  = "#a855f7"
C_PINK    = "#ec4899"
C_CYAN    = "#06b6d4"
C_INDIGO  = "#6366f1"

BG        = "#f8fafc"
SOFT      = "#f1f5f9"
PRIMARY   = "#2563eb"
SIDEBAR   = "#1e293b"
SIDEBAR_H = "#334155"
TEXT      = "#0f172a"

THEMES = {
    "dashboard":    {"bg": "#eef2ff", "card": "#ffffff", "accent": "#4f46e5",
                     "text": "#1e1b4b", "muted": "#6b7280", "border": "#c7d2fe"},
    "repository":   {"bg": "#ecfeff", "card": "#ffffff", "accent": "#0891b2",
                     "text": "#164e63", "muted": "#64748b", "border": "#a5f3fc"},
    "projects":     {"bg": "#eff6ff", "card": "#ffffff", "accent": "#2563eb",
                     "text": "#1e3a8a", "muted": "#64748b", "border": "#bfdbfe"},
    "students":     {"bg": "#f0fdf4", "card": "#ffffff", "accent": "#16a34a",
                     "text": "#14532d", "muted": "#64748b", "border": "#bbf7d0"},
    "submissions":  {"bg": "#fff7ed", "card": "#ffffff", "accent": "#ea580c",
                     "text": "#7c2d12", "muted": "#64748b", "border": "#fed7aa"},
    "reviews":      {"bg": "#faf5ff", "card": "#ffffff", "accent": "#9333ea",
                     "text": "#4c1d95", "muted": "#64748b", "border": "#e9d5ff"},
    "supervisors":  {"bg": "#f0fdfa", "card": "#ffffff", "accent": "#0d9488",
                     "text": "#134e4a", "muted": "#64748b", "border": "#99f6e4"},
    "departments":  {"bg": "#fefce8", "card": "#ffffff", "accent": "#ca8a04",
                     "text": "#713f12", "muted": "#64748b", "border": "#fef08a"},
    "progress":     {"bg": "#eef2ff", "card": "#ffffff", "accent": "#4f46e5",
                     "text": "#1e1b4b", "muted": "#64748b", "border": "#c7d2fe"},
    "analytics":    {"bg": "#f0fdf4", "card": "#ffffff", "accent": "#15803d",
                     "text": "#052e16", "muted": "#64748b", "border": "#bbf7d0"},
    "reports":      {"bg": "#fff7ed", "card": "#ffffff", "accent": "#c2410c",
                     "text": "#7c2d12", "muted": "#64748b", "border": "#fed7aa"},
    "activity":     {"bg": "#fef2f2", "card": "#ffffff", "accent": "#b91c1c",
                     "text": "#7f1d1d", "muted": "#64748b", "border": "#fecaca"},
}

GROUP_NAMES = {
    "G1": "Team Innovators",
    "G2": "Team Coders",
    "G3": "Team Builders",
    "G4": "Team Analysts",
}

DB = {
    "projects": [], "students": [], "submissions": [], "reviews": [],
    "supervisors": [], "departments": [], "deliverables": [],
    "documents": [], "activity": [], "auth": [],
}

DB["auth"] = [
    ("Ali Hassan",   "Student", "pass"),
    ("Fatima Khan",  "Student", "pass"),
    ("Usman Tariq",  "Student", "pass"),
    ("Ahmed Raza",   "Student", "pass"),
    ("Hassan Ali",   "Student", "pass"),
    ("Maryam Zahid", "Student", "pass"),
    ("Imran Shah",   "Student", "pass"),
    ("Zara Ali",     "Student", "pass"),
    ("Komal Akhtar", "Student", "pass"),
    ("Tariq Jameel", "Student", "pass"),
    ("Nadia Sultan", "Student", "pass"),
    ("Bilal Ahmed",  "Student", "pass"),
    ("Sara Khan",    "Student", "pass"),
    ("Junaid Iqbal", "Student", "pass"),
    ("Hira Fatima",  "Student", "pass"),
    ("Dr. Ahmed Khan", "Supervisor", "pass"),
    ("Dr. Sana Malik", "Supervisor", "pass"),
]

DB["students"] = [
    ("S001", "Ali Hassan",   "BSAI-21-001", "AI", "ali@biit.edu.pk",    "6", "P001", "G1"),
    ("S002", "Fatima Khan",  "BSAI-21-002", "AI", "fatima@biit.edu.pk", "6", "P001", "G1"),
    ("S003", "Usman Tariq",  "BSAI-21-003", "AI", "usman@biit.edu.pk",  "6", "P001", "G1"),
    ("S004", "Ahmed Raza",   "BSAI-21-004", "AI", "ahmed@biit.edu.pk",  "6", "P002", "G2"),
    ("S005", "Hassan Ali",   "BSAI-21-005", "AI", "hassan@biit.edu.pk", "6", "P002", "G2"),
    ("S006", "Maryam Zahid", "BSAI-21-006", "AI", "maryam@biit.edu.pk", "6", "P002", "G2"),
    ("S007", "Imran Shah",   "BSAI-21-007", "AI", "imran@biit.edu.pk",  "6", "P002", "G2"),
    ("S008", "Zara Ali",     "BSAI-21-008", "AI", "zara@biit.edu.pk",   "6", "P003", "G3"),
    ("S009", "Komal Akhtar", "BSAI-21-009", "AI", "komal@biit.edu.pk",  "6", "P003", "G3"),
    ("S010", "Tariq Jameel", "BSAI-21-010", "AI", "tariq@biit.edu.pk",  "6", "P003", "G3"),
    ("S011", "Nadia Sultan", "BSAI-21-011", "AI", "nadia@biit.edu.pk",  "6", "P003", "G3"),
    ("S012", "Bilal Ahmed",  "BSAI-21-012", "AI", "bilal@biit.edu.pk",  "6", "P003", "G3"),
    ("S013", "Sara Khan",    "BSAI-21-013", "AI", "sara@biit.edu.pk",   "6", "P004", "G4"),
    ("S014", "Junaid Iqbal", "BSAI-21-014", "AI", "junaid@biit.edu.pk", "6", "P004", "G4"),
    ("S015", "Hira Fatima",  "BSAI-21-015", "AI", "hira@biit.edu.pk",   "6", "P004", "G4"),
]

DB["supervisors"] = [
    ("SUP001", "Dr. Ahmed Khan", "AI", "ahmed@biit.edu.pk", "Professor", "5"),
    ("SUP002", "Dr. Sana Malik", "AI", "sana@biit.edu.pk",  "Lecturer",  "3"),
]

DB["projects"] = [
    ("P001", "FYP Repository System", "A web-based FYP management system",
     "2024-01-15", "2024-06-15", "Active", "On track", "SUP001"),
    ("P002", "AI Chatbot", "An AI-powered chatbot for education",
     "2024-02-01", "2024-07-01", "Active", "Good progress", "SUP002"),
    ("P003", "E-Commerce Platform", "Full-stack e-commerce platform",
     "2024-01-20", "2024-06-20", "Completed", "Delivered", "SUP001"),
    ("P004", "Data Analytics Dashboard", "Analytics dashboard for university data",
     "2024-01-10", "2024-06-10", "Active", "Started", "SUP001"),
]

DB["submissions"] = [
    ("SUB001", "report_v1.pdf",       "2024-03-15", "Submitted", "First draft report",   "P001", "S001"),
    ("SUB002", "report_v2.pdf",       "2024-04-15", "Approved",  "Final version",        "P001", "S002"),
    ("SUB003", "usman_draft.pdf",     "2024-03-18", "Submitted", "Requirements doc",     "P001", "S003"),
    ("SUB004", "chatbot_design.pdf",  "2024-03-20", "Submitted", "Design documentation", "P002", "S004"),
    ("SUB005", "hassan_report.pdf",   "2024-04-02", "Reviewed",  "Literature review",    "P002", "S005"),
    ("SUB006", "maryam_draft.pdf",    "2024-04-05", "Submitted", "System architecture",  "P002", "S006"),
    ("SUB007", "ecommerce_report.pdf","2024-04-10", "Approved",  "Completed report",     "P003", "S008"),
    ("SUB008", "komal_final.pdf",     "2024-04-12", "Approved",  "Design document",      "P003", "S009"),
    ("SUB009", "tariq_draft.pdf",     "2024-04-14", "Submitted", "Testing plan",         "P003", "S010"),
    ("SUB010", "nadia_report.pdf",    "2024-04-16", "Reviewed",  "User manual draft",    "P003", "S011"),
    ("SUB011", "analytics_v1.pdf",    "2024-03-25", "Reviewed",  "Initial analysis",     "P004", "S013"),
    ("SUB012", "junaid_draft.pdf",    "2024-03-28", "Submitted", "Data collection plan", "P004", "S014"),
    ("SUB013", "analytics_final.pdf", "2024-04-25", "Approved",  "Final dashboard",      "P004", "S015"),
]

DB["reviews"] = [
    ("R001", "Excellent structure, well documented",       "4.5", "2024-04-20", "SUB002", "SUP001"),
    ("R002", "Good work, add more details in methodology", "3.5", "2024-04-01", "SUB001", "SUP001"),
    ("R003", "Well structured requirements document",      "4.2", "2024-04-02", "SUB003", "SUP001"),
    ("R004", "Very creative chatbot design",               "5.0", "2024-04-05", "SUB004", "SUP002"),
    ("R005", "Add more citations to literature review",    "3.8", "2024-04-15", "SUB005", "SUP002"),
    ("R006", "Architecture is clear and well thought out", "4.4", "2024-04-18", "SUB006", "SUP002"),
    ("R007", "Complete report, approved",                  "4.8", "2024-05-01", "SUB007", "SUP001"),
    ("R008", "Design document is clear and complete",      "4.6", "2024-04-20", "SUB008", "SUP001"),
    ("R009", "Testing plan needs more edge cases",         "3.9", "2024-04-22", "SUB009", "SUP001"),
    ("R010", "Good user manual, add screenshots",          "4.1", "2024-04-24", "SUB010", "SUP001"),
    ("R011", "Good analysis, needs polishing",             "4.0", "2024-04-10", "SUB011", "SUP001"),
    ("R012", "Good plan, proceed with data collection",    "4.0", "2024-04-05", "SUB012", "SUP001"),
    ("R013", "Excellent final dashboard",                  "4.9", "2024-05-05", "SUB013", "SUP001"),
]


def _make_fullscreen(win):
    win.update_idletasks()
    sw = win.winfo_screenwidth()
    sh = win.winfo_screenheight()
    win.geometry(f"{sw}x{sh}+0+0")
    try:
        win.state("zoomed")
    except Exception:
        pass


def _scale(value, screen_w=1366, screen_h=768):
    return int(value * min(screen_w / 1366, screen_h / 768))


def log(action, module, detail=""):
    DB["activity"].append(
        (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), action, module, detail))


def is_date(s):
    try:
        datetime.strptime(s, "%Y-%m-%d"); return True
    except ValueError:
        return False


def is_int(s):
    try:
        int(s); return True
    except ValueError:
        return False


def is_num(s):
    try:
        float(s); return True
    except ValueError:
        return False


def format_group_label(gid):
    name = GROUP_NAMES.get(gid)
    if name:
        return f"{gid} — {name}"
    return gid or "(No Group)"


def find_group_by_input(text):
    t = text.strip().lower()
    if not t:
        return None
    for gid, name in GROUP_NAMES.items():
        if gid.lower() == t or name.lower() == t:
            return gid
    for gid, name in GROUP_NAMES.items():
        if t in name.lower():
            return gid
    return None


def get_group_members_by_id(gid):
    return [s for s in DB["students"] if len(s) > 7 and s[7] == gid]


def _find_auth(name, role):
    lname = name.strip().lower()
    for rec in DB["auth"]:
        if rec[0].lower() == lname and rec[1] == role:
            return rec
    return None


def _next_student_id():
    ids = [int(r[0][1:]) for r in DB["students"]
           if r and r[0].startswith("S") and is_int(r[0][1:])]
    return f"S{(max(ids) + 1) if ids else 1:03d}"


def _next_supervisor_id():
    ids = [int(r[0][3:]) for r in DB["supervisors"]
           if r and r[0].startswith("SUP") and is_int(r[0][3:])]
    return f"SUP{(max(ids) + 1) if ids else 1:03d}"


def _next_submission_id():
    ids = [int(s[0][3:]) for s in DB["submissions"]
           if s and s[0].startswith("SUB") and is_int(s[0][3:])]
    return f"SUB{(max(ids) + 1) if ids else 1:03d}"


def _register_and_store(name, role, password):
    DB["auth"].append((name, role, password))
    safe = re.sub(r"[^a-z0-9]", "", name.lower()) or "user"
    if role == "Student":
        sid = _next_student_id()
        DB["students"].append(
            (sid, name, f"BSAI-21-{sid[1:]}", "AI",
             f"{safe}@biit.edu.pk", "6", "", ""))
        log("REGISTER", "Student", f"{sid} {name}")
    else:
        sup = _next_supervisor_id()
        DB["supervisors"].append(
            (sup, name, "AI", f"{safe}@biit.edu.pk", "Lecturer", "3"))
        log("REGISTER", "Supervisor", f"{sup} {name}")


def find_student_by_name(name):
    for s in DB["students"]:
        if len(s) > 1 and s[1].lower() == name.lower():
            return s
    return None


def find_supervisor_by_name(name):
    for s in DB["supervisors"]:
        if len(s) > 1 and s[1].lower() == name.lower():
            return s
    return None


def find_supervisor_by_id(sid):
    for s in DB["supervisors"]:
        if s and s[0] == sid:
            return s
    return None


def find_project_by_id(pid):
    for p in DB["projects"]:
        if p and p[0] == pid:
            return p
    return None


def get_student_project(student):
    if not student or len(student) < 7:
        return None
    pid = student[6]
    if not pid:
        return None
    return find_project_by_id(pid)


def get_student_submissions(student):
    if not student:
        return []
    sid = student[0]
    return [s for s in DB["submissions"] if len(s) > 6 and s[6] == sid]


def get_group_members(student):
    if not student:
        return []
    group = student[7] if len(student) > 7 else ""
    if not group:
        return [student]
    return [s for s in DB["students"] if len(s) > 7 and s[7] == group]


def get_group_submissions(student):
    members = get_group_members(student)
    ids = [m[0] for m in members]
    return [s for s in DB["submissions"] if len(s) > 6 and s[6] in ids]


def get_group_reviews(student):
    subs = get_group_submissions(student)
    sub_ids = [s[0] for s in subs]
    return [r for r in DB["reviews"] if len(r) > 4 and r[4] in sub_ids]


def get_all_groups():
    groups = {}
    for s in DB["students"]:
        grp = s[7] if len(s) > 7 and s[7] else "(No Group)"
        groups.setdefault(grp, []).append(s)
    return sorted(groups.items())


def get_group_project(members):
    for m in members:
        p = get_student_project(m)
        if p:
            return p
    return None


def get_supervisor_students(supervisor):
    if not supervisor:
        return []
    sup_id = supervisor[0]
    my_projects = [p for p in DB["projects"]
                   if len(p) > 7 and str(p[7]) == str(sup_id)]
    proj_ids = [p[0] for p in my_projects]
    return [s for s in DB["students"]
            if len(s) > 6 and s[6] in proj_ids]


def get_supervisor_student_submission_ids(sup_id):
    sup = find_supervisor_by_id(sup_id)
    if not sup:
        return []
    students = get_supervisor_students(sup)
    student_ids = [s[0] for s in students]
    return [sub[0] for sub in DB["submissions"]
            if len(sub) > 6 and sub[6] in student_ids]


def show_all_projects_window(parent, T):
    win = tk.Toplevel(parent)
    win.title("All Projects — Full Information")
    _make_fullscreen(win)
    win.configure(bg=T["bg"])

    top = tk.Frame(win, bg=WHITE, highlightthickness=1,
                   highlightbackground=T["border"])
    top.pack(fill="x", padx=10, pady=(10, 0))
    tk.Label(top, text=f"📁  All Projects ({len(DB['projects'])})",
             font=("Segoe UI", 16, "bold"), bg=WHITE, fg=T["text"],
             padx=15, pady=10).pack(side="left")
    tk.Label(top, text="Full information for every project in the system",
             font=("Segoe UI", 10), bg=WHITE,
             fg=T["muted"]).pack(side="left", padx=5)
    button(top, "Close", T["muted"], width=10,
           cmd=win.destroy).pack(side="right", padx=15, pady=8)

    canvas = tk.Canvas(win, bg=T["bg"], highlightthickness=0)
    sb = ttk.Scrollbar(win, orient="vertical", command=canvas.yview)
    canvas.configure(yscrollcommand=sb.set)
    sb.pack(side="right", fill="y")
    canvas.pack(side="left", fill="both", expand=True, padx=10, pady=10)

    inner = tk.Frame(canvas, bg=T["bg"])
    canvas.create_window((0, 0), window=inner, anchor="nw")
    inner.bind("<Configure>",
               lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

    if not DB["projects"]:
        tk.Label(inner, text="No projects in the system.", bg=T["bg"],
                 fg=T["muted"], font=("Segoe UI", 12)).pack(pady=40)
        return

    for p in DB["projects"]:
        card = tk.Frame(inner, bg=WHITE, highlightthickness=1,
                        highlightbackground=T["border"])
        card.pack(fill="x", pady=6)
        tk.Frame(card, bg=C_BLUE, height=5).pack(fill="x")
        title = p[1] if len(p) > 1 else ""
        tk.Label(card, text=f"{p[0]} — {title}", bg=WHITE, fg=T["text"],
                 font=("Segoe UI", 12, "bold")).pack(
                     anchor="w", padx=15, pady=(10, 4))
        body = tk.Frame(card, bg=WHITE)
        body.pack(fill="x", padx=15, pady=(4, 10))
        sup_name = ""
        if len(p) > 7 and p[7]:
            s = find_supervisor_by_id(p[7])
            sup_name = f"{s[1]} ({p[7]})" if s else p[7]
        status = p[5] if len(p) > 5 else ""
        status_color = {"Approved": C_GREEN, "Active": C_BLUE,
                        "Completed": C_TEAL, "On Hold": C_ORANGE,
                        "Planned": C_PURPLE,
                        "Under Review": C_INDIGO}.get(status, C_ORANGE)
        for lbl, val in [
            ("Project ID", p[0] if len(p) > 0 else ""),
            ("Title", title),
            ("Description", p[2] if len(p) > 2 else ""),
            ("Start Date", p[3] if len(p) > 3 else ""),
            ("End Date", p[4] if len(p) > 4 else ""),
            ("Status", status),
            ("Remarks", p[6] if len(p) > 6 else ""),
            ("Supervisor ID", p[7] if len(p) > 7 else ""),
            ("Supervisor Name", sup_name or "—"),
        ]:
            row = tk.Frame(body, bg=WHITE)
            row.pack(fill="x", pady=1)
            tk.Label(row, text=f"{lbl}:", bg=WHITE, fg=T["muted"],
                     font=("Segoe UI", 9, "bold"), width=16,
                     anchor="w").pack(side="left")
            if lbl == "Status" and val:
                tk.Label(row, text=str(val), bg=status_color, fg=WHITE,
                         font=("Segoe UI", 9, "bold"),
                         padx=8, pady=1).pack(side="left")
            else:
                tk.Label(row, text=str(val) if val else "—", bg=WHITE,
                         fg=T["text"], font=("Segoe UI", 9), anchor="w",
                         wraplength=800,
                         justify="left").pack(side="left")
        assigned_groups = []
        for gid, members in get_all_groups():
            gp = get_group_project(members)
            if gp and gp[0] == p[0]:
                assigned_groups.append(
                    f"{format_group_label(gid)} ({len(members)} students)")
        tk.Frame(body, bg="#e2e8f0", height=1).pack(fill="x", pady=4)
        tk.Label(body,
                 text=f"Assigned Groups: "
                      f"{', '.join(assigned_groups) or '(none)'}",
                 bg=WHITE, fg=C_GREEN, font=("Segoe UI", 9, "bold"),
                 wraplength=800, justify="left").pack(anchor="w")


def show_all_reviews_window(parent, T):
    win = tk.Toplevel(parent)
    win.title("All Reviews — Full Information")
    _make_fullscreen(win)
    win.configure(bg=T["bg"])

    top = tk.Frame(win, bg=WHITE, highlightthickness=1,
                   highlightbackground=T["border"])
    top.pack(fill="x", padx=10, pady=(10, 0))
    tk.Label(top, text=f"⭐  All Reviews ({len(DB['reviews'])})",
             font=("Segoe UI", 16, "bold"), bg=WHITE, fg=T["text"],
             padx=15, pady=10).pack(side="left")
    tk.Label(top, text="Full information for every review in the system",
             font=("Segoe UI", 10), bg=WHITE,
             fg=T["muted"]).pack(side="left", padx=5)
    button(top, "Close", T["muted"], width=10,
           cmd=win.destroy).pack(side="right", padx=15, pady=8)

    canvas = tk.Canvas(win, bg=T["bg"], highlightthickness=0)
    sb = ttk.Scrollbar(win, orient="vertical", command=canvas.yview)
    canvas.configure(yscrollcommand=sb.set)
    sb.pack(side="right", fill="y")
    canvas.pack(side="left", fill="both", expand=True, padx=10, pady=10)

    inner = tk.Frame(canvas, bg=T["bg"])
    canvas.create_window((0, 0), window=inner, anchor="nw")
    inner.bind("<Configure>",
               lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

    if not DB["reviews"]:
        tk.Label(inner, text="No reviews in the system.", bg=T["bg"],
                 fg=T["muted"], font=("Segoe UI", 12)).pack(pady=40)
        return

    sub_lookup = {s[0]: s for s in DB["submissions"] if s}
    student_lookup = {s[0]: s for s in DB["students"] if s}
    project_lookup = {p[0]: p for p in DB["projects"] if p}

    for r in DB["reviews"]:
        rid = r[0] if len(r) > 0 else ""
        feedback = r[1] if len(r) > 1 else ""
        rating = r[2] if len(r) > 2 else ""
        rdate = r[3] if len(r) > 3 else ""
        sub_id = r[4] if len(r) > 4 else ""
        sup_id = r[5] if len(r) > 5 else ""
        sub = sub_lookup.get(sub_id)
        student_name = ""
        student_id = ""
        group_label = ""
        project_id = ""
        project_title = ""
        if sub and len(sub) > 6:
            student_id = sub[6]
            stud = student_lookup.get(student_id)
            if stud:
                student_name = stud[1]
                gid = stud[7] if len(stud) > 7 else ""
                group_label = format_group_label(gid)
            if len(sub) > 5:
                project_id = sub[5]
                proj = project_lookup.get(project_id)
                project_title = proj[1] if proj else ""
        sup = find_supervisor_by_id(sup_id)
        sup_name = sup[1] if sup else sup_id

        card = tk.Frame(inner, bg=WHITE, highlightthickness=1,
                        highlightbackground=T["border"])
        card.pack(fill="x", pady=6)
        tk.Frame(card, bg=C_PURPLE, height=5).pack(fill="x")
        hdr = tk.Frame(card, bg=WHITE)
        hdr.pack(fill="x", padx=15, pady=(10, 4))
        tk.Label(hdr, text=f"Review {rid}", bg=WHITE, fg=T["text"],
                 font=("Segoe UI", 12, "bold")).pack(side="left")
        tk.Label(hdr, text=f"★ {rating}", bg=C_YELLOW, fg=WHITE,
                 font=("Segoe UI", 10, "bold"), padx=8,
                 pady=2).pack(side="right")
        body = tk.Frame(card, bg=WHITE)
        body.pack(fill="x", padx=15, pady=(4, 10))
        tk.Label(body, text="Review Fields", bg=WHITE, fg=C_PURPLE,
                 font=("Segoe UI", 10, "bold")).pack(anchor="w",
                                                      pady=(0, 4))
        for lbl, val in [
            ("Review ID", rid), ("Feedback", feedback),
            ("Rating", rating), ("Review Date", rdate),
            ("Submission ID", sub_id), ("Supervisor ID", sup_id),
        ]:
            row = tk.Frame(body, bg=WHITE)
            row.pack(fill="x", pady=1)
            tk.Label(row, text=f"{lbl}:", bg=WHITE, fg=T["muted"],
                     font=("Segoe UI", 9, "bold"), width=16,
                     anchor="w").pack(side="left")
            tk.Label(row, text=str(val) if val else "—", bg=WHITE,
                     fg=T["text"], font=("Segoe UI", 9), anchor="w",
                     wraplength=800,
                     justify="left").pack(side="left")
        tk.Frame(body, bg="#e2e8f0", height=1).pack(fill="x", pady=4)
        tk.Label(body, text="Linked Information", bg=WHITE, fg=C_BLUE,
                 font=("Segoe UI", 10, "bold")).pack(anchor="w",
                                                      pady=(0, 4))
        for lbl, val in [
            ("Supervisor Name", sup_name),
            ("Student Name", student_name or "—"),
            ("Student ID", student_id or "—"),
            ("Group", group_label or "—"),
            ("Project ID", project_id or "—"),
            ("Project Title", project_title or "—"),
        ]:
            row = tk.Frame(body, bg=WHITE)
            row.pack(fill="x", pady=1)
            tk.Label(row, text=f"{lbl}:", bg=WHITE, fg=T["muted"],
                     font=("Segoe UI", 9, "bold"), width=16,
                     anchor="w").pack(side="left")
            tk.Label(row, text=str(val) if val else "—", bg=WHITE,
                     fg=T["text"], font=("Segoe UI", 9), anchor="w",
                     wraplength=800,
                     justify="left").pack(side="left")


class SplashScreen(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("BIIT FYP Repository")
        self.configure(bg=SECONDARY)
        _make_fullscreen(self)

        self.sw = self.winfo_screenwidth()
        self.sh = self.winfo_screenheight()
        self.cx, self.cy = self.sw // 2, self.sh // 2

        self.canvas = tk.Canvas(self, bg=SECONDARY, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", self._on_resize)

        self.rings = [
            {"r": _scale(150, self.sw, self.sh), "color": C_BLUE,
             "speed": 0.04, "angle": random.randint(0, 360)},
            {"r": _scale(200, self.sw, self.sh), "color": C_TEAL,
             "speed": -0.03, "angle": random.randint(0, 360)},
            {"r": _scale(250, self.sw, self.sh), "color": C_PURPLE,
             "speed": 0.02, "angle": random.randint(0, 360)},
        ]

        self.progress = 0
        self.steps = [
            "Initializing repository...",
            "Loading database...",
            "Preparing modules...",
            "Setting up dashboard...",
            "Almost ready...",
        ]
        self._draw_static()
        self._animate_rings()
        self._tick()

    def _on_resize(self, event):
        self.sw = event.width
        self.sh = event.height
        self.cx, self.cy = self.sw // 2, self.sh // 2
        self._draw_static()

    def _draw_static(self):
        self.canvas.delete("static")
        cx, cy = self.cx, self.cy
        logo_font = ("Segoe UI", _scale(72, self.sw, self.sh), "bold")
        sub_font = ("Segoe UI", _scale(20, self.sw, self.sh))
        bar_font = ("Segoe UI", _scale(16, self.sw, self.sh))
        pct_font = ("Segoe UI", _scale(44, self.sw, self.sh), "bold")

        self.canvas.create_text(cx, cy - _scale(200, self.sw, self.sh),
            text="BIIT", font=logo_font, fill=WHITE, tags="static")
        self.canvas.create_text(cx, cy - _scale(90, self.sw, self.sh),
            text="Final Year Project Repository",
            font=sub_font, fill="#94a3b8", tags="static")

        bw = _scale(700, self.sw, self.sh)
        bh = _scale(30, self.sw, self.sh)
        by = cy + _scale(120, self.sw, self.sh)
        self.canvas.create_rectangle(cx - bw // 2, by, cx + bw // 2, by + bh,
            outline="#1e293b", fill="#0f172a", width=0, tags="static")

        self._bar_x1 = cx - bw // 2
        self._bar_x2 = cx + bw // 2
        self._bar_y1 = by
        self._bar_y2 = by + bh

        self.prog_bar = self.canvas.create_rectangle(
            self._bar_x1, self._bar_y1, self._bar_x1, self._bar_y2,
            outline="", fill=C_BLUE, tags="dyn")

        self.prog_text = self.canvas.create_text(
            cx, by + bh + _scale(40, self.sw, self.sh),
            text=self.steps[0], font=bar_font, fill="#94a3b8", tags="static")

        self.pct_text = self.canvas.create_text(
            cx, by + bh + _scale(100, self.sw, self.sh),
            text="0%", font=pct_font, fill=WHITE, tags="static")

    def _animate_rings(self):
        cx = self.cx
        cy = self.cy - _scale(180, self.sw, self.sh)
        for i, ring in enumerate(self.rings):
            ring["angle"] += ring["speed"] * 180 / math.pi
            self.canvas.delete(f"ring{i}")
            self.canvas.create_arc(
                cx - ring["r"], cy - ring["r"] * 0.4,
                cx + ring["r"], cy + ring["r"] * 0.4,
                start=ring["angle"], extent=90,
                outline=ring["color"], width=3,
                style="arc", tags=f"ring{i}")
        self.after(50, self._animate_rings)

    def _tick(self):
        self.progress += random.choice([2, 3, 4, 5])
        if self.progress > 100:
            self.progress = 100
        width = (self._bar_x2 - self._bar_x1) * (self.progress / 100)
        self.canvas.coords(self.prog_bar,
            self._bar_x1, self._bar_y1,
            self._bar_x1 + width, self._bar_y2)
        self.canvas.itemconfig(self.pct_text, text=f"{self.progress}%")
        idx = min(len(self.steps) - 1,
                  int(self.progress / 100 * len(self.steps)))
        self.canvas.itemconfig(self.prog_text, text=self.steps[idx])

        if self.progress < 100:
            self.after(80, self._tick)
        else:
            self.after(400, self._to_welcome)

    def _to_welcome(self):
        self.destroy()
        WelcomeScreen().mainloop()


class WelcomeScreen(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("BIIT FYP Repository - Welcome")
        self.configure(bg=SECONDARY)
        _make_fullscreen(self)

        self.sw = self.winfo_screenwidth()
        self.sh = self.winfo_screenheight()
        self.cx, self.cy = self.sw // 2, self.sh // 2

        self.canvas = tk.Canvas(self, bg=SECONDARY, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", self._on_resize)

        self.dots = []
        self.btn_frame = None
        self._build()

    def _build(self):
        self.canvas.delete("all")
        cx, cy = self.cx, self.cy

        r_max = int(math.hypot(cx, cy))
        steps = 60
        for i in range(steps, 0, -1):
            r = int(r_max * i / steps)
            shade = int(20 + (i / steps) * 40)
            color = f"#{shade:02x}{shade + 10:02x}{shade + 25:02x}"
            self.canvas.create_oval(cx - r, cy - r, cx + r, cy + r,
                                    outline="", fill=color)

        title_font = ("Segoe UI", _scale(96, self.sw, self.sh), "bold")
        sub_font = ("Segoe UI", _scale(28, self.sw, self.sh))
        info_font = ("Segoe UI", _scale(16, self.sw, self.sh))

        self.canvas.create_text(cx, cy - _scale(160, self.sw, self.sh),
            text="BIIT", font=title_font, fill=WHITE)
        self.canvas.create_text(cx, cy - _scale(30, self.sw, self.sh),
            text="Final Year Project Repository",
            font=sub_font, fill="#c7d2fe")
        self.canvas.create_text(cx, cy + _scale(40, self.sw, self.sh),
            text="HASSAN MAHMOOD   •   MUAVIA ABBASI   •   BSAI-6A",
            font=info_font, fill="#94a3b8")

        self.dots = []
        colors = [C_BLUE, C_TEAL, C_GREEN, C_YELLOW,
                  C_ORANGE, C_RED, C_PURPLE, C_PINK]
        spacing = _scale(50, self.sw, self.sh)
        dot_r = _scale(10, self.sw, self.sh)
        start_x = cx - spacing * (len(colors) - 1) // 2
        dot_y = cy + _scale(130, self.sw, self.sh)

        for i, c in enumerate(colors):
            x = start_x + i * spacing
            dot = self.canvas.create_oval(x - dot_r, dot_y - dot_r,
                x + dot_r, dot_y + dot_r, fill=c, outline="")
            self.dots.append({"id": dot, "phase": i * 0.4, "x": x,
                              "y": dot_y, "r": dot_r})

        if self.btn_frame:
            self.btn_frame.destroy()
        self.btn_frame = tk.Frame(self.canvas, bg=SECONDARY)
        self.canvas.create_window(cx, cy + _scale(280, self.sw, self.sh),
                                  window=self.btn_frame)

        btn_font = ("Segoe UI", _scale(20, self.sw, self.sh), "bold")
        tk.Button(self.btn_frame, text="ENTER APPLICATION  →",
            bg=C_BLUE, fg=WHITE, font=btn_font, relief="flat", bd=0,
            padx=_scale(50, self.sw, self.sh),
            pady=_scale(18, self.sw, self.sh), cursor="hand2",
            activebackground=C_INDIGO, activeforeground=WHITE,
            command=self._to_login).pack()

        self._pulse_dots()

    def _on_resize(self, event):
        self.sw = event.width
        self.sh = event.height
        self.cx, self.cy = self.sw // 2, self.sh // 2
        self._build()

    def _pulse_dots(self):
        t = datetime.now().timestamp()
        for d in self.dots:
            scale = 1 + 0.5 * math.sin(t * 3 + d["phase"])
            r = d["r"] * scale
            self.canvas.coords(d["id"], d["x"] - r, d["y"] - r,
                               d["x"] + r, d["y"] + r)
        self.after(60, self._pulse_dots)

    def _to_login(self):
        self.destroy()
        LoginWindow().mainloop()


class LoginWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("BIIT FYP Repository - Login")
        self.configure(bg="#eef2ff")
        _make_fullscreen(self)

        self.sw = self.winfo_screenwidth()
        self.sh = self.winfo_screenheight()

        outer = tk.Frame(self, bg="#eef2ff")
        outer.pack(fill="both", expand=True)

        card_w = _scale(620, self.sw, self.sh)
        card_h = _scale(720, self.sw, self.sh)

        self.card = tk.Frame(outer, bg=WHITE, highlightthickness=1,
                             highlightbackground="#c7d2fe",
                             width=card_w, height=card_h)
        self.card.place(relx=0.5, rely=0.5, anchor="center")
        self.card.pack_propagate(False)

        top = tk.Frame(self.card, bg=SECONDARY,
                       height=_scale(180, self.sw, self.sh))
        top.pack(fill="x"); top.pack_propagate(False)

        tk.Label(top, text="BIIT FYP REPOSITORY",
                 font=("Segoe UI", _scale(30, self.sw, self.sh), "bold"),
                 bg=SECONDARY, fg=WHITE).pack(
                     pady=(_scale(30, self.sw, self.sh), 6))
        tk.Label(top, text="Final Year Project Management System",
                 font=("Segoe UI", _scale(14, self.sw, self.sh)),
                 bg=SECONDARY, fg="#94a3b8").pack()

        dots = tk.Frame(top, bg=SECONDARY)
        dots.pack(pady=_scale(15, self.sw, self.sh))
        self.dot_widgets = []
        dot_size = _scale(16, self.sw, self.sh)
        for c in [C_BLUE, C_TEAL, C_GREEN, C_YELLOW,
                  C_ORANGE, C_RED, C_PURPLE]:
            f = tk.Frame(dots, bg=c, width=dot_size, height=dot_size)
            f.pack(side="left", padx=3)
            self.dot_widgets.append(f)

        inner = tk.Frame(self.card, bg=WHITE)
        inner.pack(padx=_scale(40, self.sw, self.sh),
                   pady=_scale(20, self.sw, self.sh),
                   fill="x")

        tk.Label(inner, text="Sign In", bg=WHITE, fg="#1e1b4b",
                 font=("Segoe UI", _scale(20, self.sw, self.sh), "bold")
                 ).pack(anchor="w",
                        pady=(0, _scale(4, self.sw, self.sh)))
        tk.Label(inner,
                 text="New users are automatically registered on first login.",
                 bg=WHITE, fg="#64748b",
                 font=("Segoe UI", _scale(10, self.sw, self.sh))
                 ).pack(anchor="w",
                        pady=(0, _scale(15, self.sw, self.sh)))

        label_font = ("Segoe UI", _scale(11, self.sw, self.sh), "bold")
        entry_font = ("Segoe UI", _scale(13, self.sw, self.sh))

        tk.Label(inner, text="Login As", font=label_font, bg=WHITE,
                 fg="#1e1b4b", anchor="w").pack(fill="x")
        self.role = ttk.Combobox(inner, values=["Student", "Supervisor"],
                                 state="readonly", font=entry_font)
        self.role.set("Student")
        self.role.pack(fill="x",
                       pady=(4, _scale(12, self.sw, self.sh)),
                       ipady=_scale(6, self.sw, self.sh))

        tk.Label(inner, text="Full Name", font=label_font, bg=WHITE,
                 fg="#1e1b4b", anchor="w").pack(fill="x")
        self.u = tk.Entry(inner, font=entry_font, bd=1, relief="solid")
        self.u.pack(fill="x",
                    pady=(4, _scale(12, self.sw, self.sh)),
                    ipady=_scale(8, self.sw, self.sh))

        tk.Label(inner, text="Password", font=label_font, bg=WHITE,
                 fg="#1e1b4b", anchor="w").pack(fill="x")
        self.p = tk.Entry(inner, font=entry_font, show="*", bd=1,
                          relief="solid")
        self.p.pack(fill="x",
                    pady=(4, _scale(20, self.sw, self.sh)),
                    ipady=_scale(8, self.sw, self.sh))

        tk.Button(inner, text="SIGN IN", bg=C_INDIGO, fg=WHITE,
                  font=("Segoe UI", _scale(14, self.sw, self.sh), "bold"),
                  relief="flat", cursor="hand2",
                  activebackground=SECONDARY, activeforeground=WHITE,
                  command=self._login).pack(
                      fill="x", ipady=_scale(12, self.sw, self.sh))

        tk.Label(outer,
            text="BIIT FINAL YEAR PROJECT | SUBMITTED TO SIR HAMMAD",
            bg=SECONDARY, fg="#94a3b8",
            font=("Segoe UI", _scale(10, self.sw, self.sh)),
            pady=_scale(10, self.sw, self.sh)
            ).pack(side="bottom", fill="x")

        self._pulse(0)
        self.bind("<Return>", lambda e: self._login())

    def _pulse(self, i):
        base = _scale(16, self.sw, self.sh)
        for idx, d in enumerate(self.dot_widgets):
            scale = base + int(4 * math.sin(i * 0.3 + idx * 0.6))
            d.config(width=scale, height=scale)
        self.after(120, lambda: self._pulse(i + 1))

    def _login(self):
        name = self.u.get().strip()
        pwd = self.p.get().strip()
        role = self.role.get()

        if not name or not pwd:
            messagebox.showwarning("Missing",
                                   "Enter both name and password.")
            return

        rec = _find_auth(name, role)

        if rec is None:
            _register_and_store(name, role, pwd)
            log("LOGIN", "Auth",
                f"New {role} '{name}' registered and logged in")
            self.destroy()
            MainWindow(role, name).mainloop()
            return

        if rec[2] == pwd:
            log("LOGIN", "Auth", f"{role} '{name}' logged in")
            self.destroy()
            MainWindow(role, name).mainloop()
        else:
            messagebox.showerror(
                "Login Failed",
                f"A {role.lower()} named '{name}' already exists.\n"
                f"Enter the correct password for that name.")
            self.p.delete(0, tk.END)
            self.p.focus()


class EndingScreen(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("BIIT FYP Repository - Goodbye")
        self.configure(bg=SECONDARY)
        _make_fullscreen(self)

        self.sw = self.winfo_screenwidth()
        self.sh = self.winfo_screenheight()
        self.cx, self.cy = self.sw // 2, self.sh // 2

        self.canvas = tk.Canvas(self, bg=SECONDARY, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", self._on_resize)

        self.dots = []
        self.btn_frame = None
        self._build()

    def _build(self):
        self.canvas.delete("all")
        cx, cy = self.cx, self.cy

        r_max = int(math.hypot(cx, cy))
        steps = 60
        for i in range(steps, 0, -1):
            r = int(r_max * i / steps)
            shade = int(15 + (i / steps) * 30)
            color = f"#{shade:02x}{shade + 5:02x}{shade + 15:02x}"
            self.canvas.create_oval(cx - r, cy - r, cx + r, cy + r,
                                    outline="", fill=color)

        title_font = ("Segoe UI", _scale(80, self.sw, self.sh), "bold")
        sub_font = ("Segoe UI", _scale(26, self.sw, self.sh))
        info_font = ("Segoe UI", _scale(16, self.sw, self.sh))

        self.canvas.create_text(cx, cy - _scale(160, self.sw, self.sh),
            text="Thank You", font=title_font, fill=WHITE)
        self.canvas.create_text(cx, cy - _scale(30, self.sw, self.sh),
            text="Session completed successfully",
            font=sub_font, fill="#c7d2fe")
        self.canvas.create_text(cx, cy + _scale(40, self.sw, self.sh),
            text="All data has been saved securely.",
            font=info_font, fill="#94a3b8")

        self.dots = []
        colors = [C_BLUE, C_TEAL, C_GREEN, C_YELLOW,
                  C_ORANGE, C_RED, C_PURPLE, C_PINK]
        spacing = _scale(50, self.sw, self.sh)
        dot_r = _scale(10, self.sw, self.sh)
        start_x = cx - spacing * (len(colors) - 1) // 2
        dot_y = cy + _scale(130, self.sw, self.sh)

        for i, c in enumerate(colors):
            x = start_x + i * spacing
            dot = self.canvas.create_oval(x - dot_r, dot_y - dot_r,
                x + dot_r, dot_y + dot_r, fill=c, outline="")
            self.dots.append({"id": dot, "phase": i * 0.4,
                              "x": x, "y": dot_y, "r": dot_r})

        if self.btn_frame:
            self.btn_frame.destroy()
        self.btn_frame = tk.Frame(self.canvas, bg=SECONDARY)
        self.canvas.create_window(cx, cy + _scale(280, self.sw, self.sh),
                                  window=self.btn_frame)

        btn_font = ("Segoe UI", _scale(16, self.sw, self.sh), "bold")
        pad_x = _scale(40, self.sw, self.sh)
        pad_y = _scale(14, self.sw, self.sh)

        tk.Button(self.btn_frame, text="CLOSE APPLICATION",
            bg=C_RED, fg=WHITE, font=btn_font, relief="flat", bd=0,
            padx=pad_x, pady=pad_y, cursor="hand2",
            activebackground="#b91c1c", activeforeground=WHITE,
            command=self.destroy).pack(side="left", padx=8)

        tk.Button(self.btn_frame, text="LOGIN AGAIN  ↺",
            bg=C_BLUE, fg=WHITE, font=btn_font, relief="flat", bd=0,
            padx=pad_x, pady=pad_y, cursor="hand2",
            activebackground=C_INDIGO, activeforeground=WHITE,
            command=self._restart).pack(side="left", padx=8)

        tk.Label(self,
            text="BIIT FINAL YEAR PROJECT | SUBMITTED TO SIR HAMMAD",
            bg=SECONDARY, fg="#475569",
            font=("Segoe UI", _scale(10, self.sw, self.sh)),
            pady=_scale(10, self.sw, self.sh)
            ).pack(side="bottom", fill="x")

        self._pulse_dots()

    def _on_resize(self, event):
        self.sw = event.width
        self.sh = event.height
        self.cx, self.cy = self.sw // 2, self.sh // 2
        self._build()

    def _pulse_dots(self):
        t = datetime.now().timestamp()
        for d in self.dots:
            scale = 1 + 0.5 * math.sin(t * 3 + d["phase"])
            r = d["r"] * scale
            self.canvas.coords(d["id"], d["x"] - r, d["y"] - r,
                               d["x"] + r, d["y"] + r)
        self.after(60, self._pulse_dots)

    def _restart(self):
        self.destroy()
        SplashScreen().mainloop()


def entry(parent, w=28):
    return tk.Entry(parent, width=w, font=("Segoe UI", 10), bd=1,
                    relief="solid")


def combo(parent, values, w=26):
    return ttk.Combobox(parent, values=values, width=w,
                        state="readonly", font=("Segoe UI", 10))


def button(parent, text, color=PRIMARY, width=10, cmd=None):
    b = tk.Button(parent, text=text, bg=color, fg=WHITE, width=width,
                  font=("Segoe UI", 9, "bold"), relief="flat", bd=0,
                  cursor="hand2", activebackground=SECONDARY,
                  activeforeground=WHITE)
    if cmd: b.configure(command=cmd)
    return b


def clear_form(fields):
    for w in fields.values():
        if isinstance(w, ttk.Combobox): w.set("")
        else: w.delete(0, tk.END)


def stat(parent, title, value, color=PRIMARY, theme=None):
    if theme is None:
        theme = THEMES["dashboard"]
    card = tk.Frame(parent, bg=WHITE, highlightthickness=1,
                    highlightbackground=theme["border"],
                    width=190, height=88)
    card.pack(side="left", padx=6, pady=6)
    card.pack_propagate(False)
    tk.Frame(card, bg=color, height=4).pack(fill="x")
    tk.Label(card, text=title, bg=WHITE, fg=theme["muted"],
             font=("Segoe UI", 9)).pack(anchor="w", padx=12, pady=(8, 0))
    tk.Label(card, text=str(value), bg=WHITE, fg=color,
             font=("Segoe UI", 20, "bold")).pack(anchor="w", padx=12)


class RepositoryFrame(tk.Frame):
    def __init__(self, parent):
        self.T = THEMES["repository"]
        super().__init__(parent, bg=self.T["bg"])

        top = tk.Frame(self, bg=WHITE, highlightthickness=1,
                       highlightbackground=self.T["border"])
        top.pack(fill="x", padx=10, pady=(10, 0))
        tk.Label(top, text="📁  Repository", bg=WHITE, fg=self.T["text"],
                 font=("Segoe UI", 16, "bold")).pack(side="left",
                                                     padx=15, pady=10)
        button(top, "Upload", self.T["accent"], width=10,
               cmd=self._upload).pack(side="right", padx=15, pady=8)

        self.body = tk.Frame(self, bg=self.T["bg"])
        self.body.pack(fill="both", expand=True, padx=10, pady=8)
        self._render()

    def _upload(self):
        path = filedialog.askopenfilename(
            filetypes=[("All Files", "*.*")])
        if not path: return
        name = os.path.basename(path)
        ext = os.path.splitext(name)[1].lower().replace(".", "").upper() or "FILE"
        size = os.path.getsize(path) // 1024
        DB["documents"].append({
            "name": name, "type": ext,
            "date": datetime.now().strftime("%d %b %Y"),
            "size": f"{size} KB" if size < 1024 else f"{size/1024:.1f} MB",
            "author": "admin", "path": path,
        })
        log("UPLOAD", "Repository", name)
        self._render()

    def _render(self):
        for w in self.body.winfo_children(): w.destroy()
        docs = DB["documents"]
        if not docs:
            tk.Label(self.body, text="No documents. Click Upload to begin.",
                     bg=self.T["bg"], fg=self.T["muted"],
                     font=("Segoe UI", 12)).pack(pady=40)
            return
        for d in docs:
            row = tk.Frame(self.body, bg=WHITE, highlightthickness=1,
                           highlightbackground=self.T["border"])
            row.pack(fill="x", pady=3)
            tk.Label(row, text=f"📄 {d['name']}", bg=WHITE,
                     fg=self.T["text"],
                     font=("Segoe UI", 10, "bold")).pack(side="left",
                                                          padx=12, pady=8)
            tk.Label(row, text=f"{d['type']} | {d['date']} | {d['size']}",
                     bg=WHITE, fg=self.T["muted"],
                     font=("Segoe UI", 9)).pack(side="right", padx=12)


class DashboardFrame(tk.Frame):
    def __init__(self, parent):
        self.T = THEMES["dashboard"]
        super().__init__(parent, bg=self.T["bg"])
        tk.Label(self, text="DASHBOARD", font=("Segoe UI", 20, "bold"),
                 bg=self.T["bg"], fg=self.T["text"]).pack(
                     pady=10, anchor="w", padx=20)
        cards = tk.Frame(self, bg=self.T["bg"]); cards.pack(fill="x", padx=15)
        stat(cards, "Projects", len(DB["projects"]), C_BLUE, self.T)
        stat(cards, "Students", len(DB["students"]), C_GREEN, self.T)
        stat(cards, "Submissions", len(DB["submissions"]), C_ORANGE, self.T)
        stat(cards, "Reviews", len(DB["reviews"]), C_PURPLE, self.T)
        cards2 = tk.Frame(self, bg=self.T["bg"]); cards2.pack(fill="x", padx=15)
        stat(cards2, "Supervisors", len(DB["supervisors"]), C_TEAL, self.T)
        stat(cards2, "Documents", len(DB["documents"]), C_YELLOW, self.T)
        stat(cards2, "Groups", len(get_all_groups()), C_INDIGO, self.T)


class AnalyticsFrame(tk.Frame):
    def __init__(self, parent):
        self.T = THEMES["analytics"]
        super().__init__(parent, bg=self.T["bg"])
        tk.Label(self, text="ANALYTICS & STATISTICS",
                 font=("Segoe UI", 18, "bold"), bg=self.T["bg"],
                 fg=self.T["text"]).pack(pady=10, anchor="w", padx=20)
        cards = tk.Frame(self, bg=self.T["bg"]); cards.pack(fill="x", padx=15)
        total = sum(len(v) for k, v in DB.items() if k != "activity")
        stat(cards, "Total Records", total, C_BLUE, self.T)
        stat(cards, "Activities", len(DB["activity"]), C_GREEN, self.T)
        stat(cards, "Documents", len(DB["documents"]), C_PURPLE, self.T)

        tk.Label(self, text="Group Member Counts (each group has 3–5)",
                 bg=self.T["bg"], fg=self.T["text"],
                 font=("Segoe UI", 12, "bold")).pack(anchor="w",
                                                      padx=25, pady=(15, 4))
        for gid, members in get_all_groups():
            row = tk.Frame(self, bg=WHITE, highlightthickness=1,
                           highlightbackground=self.T["border"])
            row.pack(fill="x", padx=20, pady=2)
            tk.Label(row, text=f"{format_group_label(gid)}",
                     bg=WHITE, fg=self.T["text"],
                     font=("Segoe UI", 10, "bold")).pack(
                         side="left", padx=12, pady=6)
            count = len(members)
            color = C_GREEN if 3 <= count <= 5 else C_RED
            tk.Label(row,
                     text=f"{count} member(s)  "
                          f"({'OK' if 3 <= count <= 5 else 'out of 3–5'})",
                     bg=WHITE, fg=color,
                     font=("Segoe UI", 9, "bold")).pack(
                         side="right", padx=12)


class ReportsFrame(tk.Frame):
    def __init__(self, parent):
        self.T = THEMES["reports"]
        super().__init__(parent, bg=self.T["bg"])
        tk.Label(self, text="REPORTS", font=("Segoe UI", 18, "bold"),
                 bg=self.T["bg"], fg=self.T["text"]).pack(
                     pady=10, anchor="w", padx=20)
        bar = tk.Frame(self, bg=self.T["bg"])
        bar.pack(pady=10, padx=20, anchor="w")
        for label, key in [
            ("Projects", "projects"), ("Students", "students"),
            ("Submissions", "submissions"), ("Reviews", "reviews"),
            ("Supervisors", "supervisors"),
        ]:
            button(bar, label, self.T["accent"], width=12,
                   cmd=lambda k=key: self._gen(k)).pack(side="left",
                                                        padx=3, pady=3)
        self.out = tk.Frame(self, bg=WHITE, highlightthickness=1,
                            highlightbackground=self.T["border"])
        self.out.pack(fill="both", expand=True, padx=20, pady=10)
        tk.Label(self.out, text="Choose a module to see its report.",
                 bg=WHITE, fg=self.T["muted"],
                 font=("Segoe UI", 11)).pack(pady=30)

    def _gen(self, key):
        for w in self.out.winfo_children(): w.destroy()
        rows = DB[key]
        tk.Label(self.out, text=f"REPORT: {key.upper()}", bg=WHITE,
                 fg=self.T["text"],
                 font=("Segoe UI", 14, "bold")).pack(
                     anchor="w", padx=20, pady=(15, 5))
        tk.Label(self.out, text=f"Total Records: {len(rows)}", bg=WHITE,
                 fg=self.T["muted"], font=("Segoe UI", 10)).pack(
                     anchor="w", padx=20, pady=(0, 10))
        if not rows:
            tk.Label(self.out, text="No data available.", bg=WHITE,
                     fg=self.T["muted"],
                     font=("Segoe UI", 11)).pack(pady=30)
            return
        for r in rows:
            row = tk.Frame(self.out, bg="#f8fafc")
            row.pack(fill="x", padx=20, pady=2)
            tk.Label(row, text=" | ".join(str(x) for x in r),
                     bg="#f8fafc", fg=self.T["text"],
                     font=("Segoe UI", 9), anchor="w",
                     justify="left").pack(fill="x", padx=10, pady=4)


class ActivityLogFrame(tk.Frame):
    def __init__(self, parent):
        self.T = THEMES["activity"]
        super().__init__(parent, bg=self.T["bg"])
        tk.Label(self, text="ACTIVITY LOG", font=("Segoe UI", 18, "bold"),
                 bg=self.T["bg"], fg=self.T["text"]).pack(
                     pady=10, anchor="w", padx=20)
        cards = tk.Frame(self, bg=self.T["bg"]); cards.pack(fill="x", padx=15)
        stat(cards, "Total", len(DB["activity"]), C_BLUE, self.T)
        stat(cards, "Inserts",
             sum(1 for a in DB["activity"] if a[1] == "INSERT"),
             C_GREEN, self.T)

        wrap = tk.Frame(self, bg=WHITE, highlightthickness=1,
                        highlightbackground=self.T["border"])
        wrap.pack(fill="both", expand=True, padx=20, pady=15)
        for a in reversed(DB["activity"][-100:]):
            row = tk.Frame(wrap, bg="#f8fafc")
            row.pack(fill="x", padx=5, pady=1)
            tk.Label(row, text=f"{a[0]} | {a[1]} | {a[2]} | {a[3]}",
                     bg="#f8fafc", fg=self.T["text"],
                     font=("Segoe UI", 9),
                     anchor="w").pack(fill="x", padx=5)


class StudentProjectPage(tk.Frame):
    def __init__(self, parent, username):
        self.T = THEMES["projects"]
        super().__init__(parent, bg=self.T["bg"])

        tk.Label(self, text="PROJECT", font=("Segoe UI", 18, "bold"),
                 bg=self.T["bg"], fg=self.T["text"]).pack(
                     pady=(20, 6), padx=20, anchor="w")
        tk.Label(self, text="All groups and their assigned projects "
                            "(each group has 3, 4 or 5 students)",
                 bg=self.T["bg"], fg=self.T["muted"],
                 font=("Segoe UI", 11)).pack(padx=25, anchor="w")

        me = find_student_by_name(username)
        my_group = (me[7] if me and len(me) > 7 else "")

        canvas = tk.Canvas(self, bg=self.T["bg"], highlightthickness=0)
        sb = ttk.Scrollbar(self, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True, padx=20, pady=15)

        inner = tk.Frame(canvas, bg=self.T["bg"])
        canvas.create_window((0, 0), window=inner, anchor="nw")
        inner.bind("<Configure>",
                   lambda e: canvas.configure(
                       scrollregion=canvas.bbox("all")))

        all_groups = get_all_groups()
        if not all_groups:
            tk.Label(inner, text="No groups registered yet.",
                     bg=self.T["bg"], fg=self.T["muted"],
                     font=("Segoe UI", 12)).pack(pady=40)
            return

        for grp_name, members in all_groups:
            is_mine = (grp_name == my_group)
            count = len(members)

            gcard = tk.Frame(inner, bg=WHITE,
                             highlightthickness=2 if is_mine else 1,
                             highlightbackground=C_BLUE if is_mine
                             else self.T["border"])
            gcard.pack(fill="x", pady=8)

            tk.Frame(gcard, bg=C_BLUE if is_mine else C_GREEN,
                     height=6).pack(fill="x")

            hdr = tk.Frame(gcard, bg=WHITE)
            hdr.pack(fill="x", padx=15, pady=(10, 6))
            tk.Label(hdr, text=f"Group: {format_group_label(grp_name)}",
                     bg=WHITE, fg=self.T["text"],
                     font=("Segoe UI", 13, "bold")).pack(side="left")
            if is_mine:
                tk.Label(hdr, text="(Your Group)", bg=C_BLUE, fg=WHITE,
                         font=("Segoe UI", 9, "bold"),
                         padx=8, pady=2).pack(side="left", padx=10)
            count_color = C_GREEN if 3 <= count <= 5 else C_RED
            tk.Label(hdr, text=f"{count} member(s)",
                     bg=WHITE, fg=count_color,
                     font=("Segoe UI", 10, "bold")).pack(side="right")

            project = get_group_project(members)
            if project:
                pcard = tk.Frame(gcard, bg="#f8fafc",
                                 highlightthickness=1,
                                 highlightbackground="#e2e8f0")
                pcard.pack(fill="x", padx=15, pady=4)
                tk.Label(pcard, text="Assigned Project", bg="#f8fafc",
                         fg=C_BLUE,
                         font=("Segoe UI", 10, "bold")).pack(
                             anchor="w", padx=10, pady=(6, 4))

                for lbl, val in [
                    ("Project ID", project[0]),
                    ("Title", project[1] if len(project) > 1 else ""),
                    ("Description", project[2] if len(project) > 2 else ""),
                    ("Start", project[3] if len(project) > 3 else ""),
                    ("End", project[4] if len(project) > 4 else ""),
                    ("Status", project[5] if len(project) > 5 else ""),
                    ("Remarks", project[6] if len(project) > 6 else ""),
                ]:
                    row = tk.Frame(pcard, bg="#f8fafc")
                    row.pack(fill="x", padx=10, pady=1)
                    tk.Label(row, text=f"{lbl}:", bg="#f8fafc",
                             fg=self.T["muted"],
                             font=("Segoe UI", 9, "bold"), width=14,
                             anchor="w").pack(side="left")
                    tk.Label(row, text=str(val), bg="#f8fafc",
                             fg=self.T["text"], font=("Segoe UI", 9),
                             anchor="w", wraplength=650,
                             justify="left").pack(side="left")

                if len(project) > 7 and project[7]:
                    sup = find_supervisor_by_id(project[7])
                    sup_name = sup[1] if sup else project[7]
                    row = tk.Frame(pcard, bg="#f8fafc")
                    row.pack(fill="x", padx=10, pady=(1, 6))
                    tk.Label(row, text="Supervisor:", bg="#f8fafc",
                             fg=self.T["muted"],
                             font=("Segoe UI", 9, "bold"), width=14,
                             anchor="w").pack(side="left")
                    tk.Label(row, text=f"{sup_name} ({project[7]})",
                             bg="#f8fafc", fg=self.T["text"],
                             font=("Segoe UI", 9),
                             anchor="w").pack(side="left")
            else:
                tk.Label(gcard,
                         text="No project assigned to this group yet.",
                         bg=WHITE, fg=self.T["muted"],
                         font=("Segoe UI", 10)).pack(anchor="w",
                                                      padx=15, pady=6)

            tk.Label(gcard, text="Members", bg=WHITE, fg=C_GREEN,
                     font=("Segoe UI", 10, "bold")).pack(
                         anchor="w", padx=15, pady=(6, 4))

            for m in members:
                mrow = tk.Frame(gcard, bg="#f8fafc",
                                highlightthickness=1,
                                highlightbackground="#e2e8f0")
                mrow.pack(fill="x", padx=15, pady=2)
                info = (
                    f"SID: {m[0]}   |   Name: {m[1]}   |   "
                    f"Roll: {m[2] if len(m) > 2 else ''}   |   "
                    f"Dept: {m[3] if len(m) > 3 else ''}   |   "
                    f"Email: {m[4] if len(m) > 4 else ''}   |   "
                    f"Batch: {m[5] if len(m) > 5 else ''}"
                )
                tk.Label(mrow, text=info, bg="#f8fafc",
                         fg=self.T["text"], font=("Segoe UI", 9),
                         anchor="w", justify="left").pack(
                             fill="x", padx=10, pady=6)
            tk.Frame(gcard, bg=WHITE, height=8).pack()


class StudentSubmissionPage(tk.Frame):
    def __init__(self, parent, username):
        self.T = THEMES["submissions"]
        super().__init__(parent, bg=self.T["bg"])
        self.username = username
        self.student = find_student_by_name(username)

        top = tk.Frame(self, bg=self.T["bg"])
        top.pack(fill="x", padx=20, pady=(20, 6))
        tk.Label(top, text="SUBMISSION", font=("Segoe UI", 18, "bold"),
                 bg=self.T["bg"], fg=self.T["text"]).pack(side="left")
        button(top, "↻ Refresh", C_INDIGO, width=10,
               cmd=self._show_mine).pack(side="right")

        tk.Label(self, text=f"Submissions of: {username}",
                 bg=self.T["bg"], fg=self.T["muted"],
                 font=("Segoe UI", 11)).pack(padx=25, anchor="w")

        if not self.student:
            self._msg_page("Student record not found.")
            return

        project = get_student_project(self.student)
        grp_id = self.student[7] if len(self.student) > 7 else ""

        self.main_canvas = tk.Canvas(self, bg=self.T["bg"],
                                     highlightthickness=0)
        sb = ttk.Scrollbar(self, orient="vertical",
                           command=self.main_canvas.yview)
        self.main_canvas.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        self.main_canvas.pack(side="left", fill="both", expand=True,
                              padx=20, pady=(6, 15))

        self.main_inner = tk.Frame(self.main_canvas, bg=self.T["bg"])
        self.main_canvas.create_window((0, 0), window=self.main_inner,
                                       anchor="nw")
        self.main_inner.bind(
            "<Configure>",
            lambda e: self.main_canvas.configure(
                scrollregion=self.main_canvas.bbox("all")))

        if project:
            form_card = tk.Frame(self.main_inner, bg=WHITE,
                                 highlightthickness=1,
                                 highlightbackground=self.T["border"])
            form_card.pack(fill="x", pady=(0, 8))
            tk.Frame(form_card, bg=C_ORANGE, height=5).pack(fill="x")
            tk.Label(form_card, text="Submit New Report",
                     bg=WHITE, fg=self.T["text"],
                     font=("Segoe UI", 12, "bold")).pack(
                         anchor="w", padx=15, pady=(10, 6))
            tk.Label(form_card,
                     text=f"Project: {project[0]} — {project[1]}",
                     bg=WHITE, fg=self.T["muted"],
                     font=("Segoe UI", 9)).pack(anchor="w", padx=15)

            form = tk.Frame(form_card, bg=WHITE)
            form.pack(padx=15, pady=(6, 10), anchor="w")

            tk.Label(form, text="Report File", bg=WHITE,
                     fg=self.T["text"], font=("Segoe UI", 9, "bold"),
                     width=14, anchor="w").grid(
                         row=0, column=0, padx=5, pady=3, sticky="w")
            file_entry = tk.Entry(form, width=32,
                                  font=("Segoe UI", 10), bd=1,
                                  relief="solid")
            file_entry.grid(row=0, column=1, padx=5, pady=3, ipady=3)

            tk.Label(form, text="Date (yyyy-mm-dd)", bg=WHITE,
                     fg=self.T["text"], font=("Segoe UI", 9, "bold"),
                     width=14, anchor="w").grid(
                         row=1, column=0, padx=5, pady=3, sticky="w")
            date_entry = tk.Entry(form, width=32,
                                  font=("Segoe UI", 10), bd=1,
                                  relief="solid")
            date_entry.grid(row=1, column=1, padx=5, pady=3, ipady=3)
            date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))

            tk.Label(form, text="Remarks", bg=WHITE,
                     fg=self.T["text"], font=("Segoe UI", 9, "bold"),
                     width=14, anchor="w").grid(
                         row=2, column=0, padx=5, pady=3, sticky="w")
            remarks_entry = tk.Entry(form, width=32,
                                     font=("Segoe UI", 10), bd=1,
                                     relief="solid")
            remarks_entry.grid(row=2, column=1, padx=5, pady=3, ipady=3)

            def do_submit():
                report = file_entry.get().strip()
                d = date_entry.get().strip()
                remarks = remarks_entry.get().strip()
                if not report or not d:
                    messagebox.showerror(
                        "Error", "Report file and date are required.")
                    return
                if not is_date(d):
                    messagebox.showerror(
                        "Error", "Date must be yyyy-mm-dd.")
                    return
                sid = _next_submission_id()
                DB["submissions"].append(
                    (sid, report, d, "Submitted", remarks,
                     project[0], self.student[0]))
                log("INSERT", "Submission",
                    f"{sid} by {self.student[1]}")
                messagebox.showinfo("Submitted",
                                    f"Submission {sid} created.")
                file_entry.delete(0, tk.END)
                remarks_entry.delete(0, tk.END)
                self._show_mine()

            button(form, "Submit", self.T["accent"], width=12,
                   cmd=do_submit).grid(row=3, column=0, columnspan=2,
                                       pady=8)
        else:
            tk.Label(self.main_inner,
                     text="No project assigned yet — cannot submit.",
                     bg=self.T["bg"], fg=self.T["muted"],
                     font=("Segoe UI", 11)).pack(anchor="w", pady=8)

        check_card = tk.Frame(self.main_inner, bg=WHITE,
                              highlightthickness=1,
                              highlightbackground=self.T["border"])
        check_card.pack(fill="x", pady=(0, 8))
        tk.Frame(check_card, bg=C_INDIGO, height=5).pack(fill="x")
        tk.Label(check_card,
                 text="🔍 Check Submissions by Group or Student",
                 bg=WHITE, fg=self.T["text"],
                 font=("Segoe UI", 12, "bold")).pack(
                     anchor="w", padx=15, pady=(10, 6))

        check_row = tk.Frame(check_card, bg=WHITE)
        check_row.pack(padx=15, pady=(0, 4), anchor="w")

        tk.Label(check_row, text="Search:", bg=WHITE,
                 fg=self.T["text"], font=("Segoe UI", 9, "bold"),
                 width=10, anchor="w").pack(side="left")
        self.check_input = tk.Entry(check_row, width=30,
                                    font=("Segoe UI", 10), bd=1,
                                    relief="solid")
        self.check_input.pack(side="left", padx=5, ipady=3)
        self.check_input.insert(0, format_group_label(grp_id))
        self.check_input.bind("<Return>", lambda e: self._do_check())

        button(check_row, "Check", C_INDIGO, width=10,
               cmd=self._do_check).pack(side="left", padx=3)
        button(check_row, "My Submissions", C_GREEN, width=14,
               cmd=self._show_mine).pack(side="left", padx=3)
        button(check_row, "Show All", C_PURPLE, width=10,
               cmd=self._show_all).pack(side="left", padx=3)

        groups_text = "  |  ".join(
            [f"{gid} ({name})" for gid, name in GROUP_NAMES.items()])
        tk.Label(check_card, text=f"Available groups: {groups_text}",
                 bg=WHITE, fg=self.T["muted"],
                 font=("Segoe UI", 8), wraplength=900,
                 justify="left").pack(anchor="w", padx=15, pady=(0, 10))

        self.display_area = tk.Frame(self.main_inner, bg=self.T["bg"])
        self.display_area.pack(fill="both", expand=True, pady=(8, 0))

        self._show_mine()

    def _do_check(self):
        text = self.check_input.get().strip()
        if not text:
            self._show_mine()
            return
        gid = find_group_by_input(text)
        if gid:
            members = get_group_members_by_id(gid)
            subs = []
            for m in members:
                subs.extend(get_student_submissions(m))
            self._render_submissions(
                subs,
                f"Submissions for {format_group_label(gid)}  "
                f"({len(members)} member(s), {len(subs)} submission(s))")
            return
        student = find_student_by_name(text)
        if student:
            subs = get_student_submissions(student)
            grp = student[7] if len(student) > 7 else ""
            self._render_submissions(
                subs,
                f"Submissions by {student[1]} ({student[0]})  —  "
                f"Group: {format_group_label(grp)}  ({len(subs)} record(s))")
            return
        self._clear_display()
        tk.Label(self.display_area,
                 text=f"No group or student found for '{text}'.",
                 bg=self.T["bg"], fg=C_RED,
                 font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=20)

    def _show_all(self):
        self._render_submissions(
            list(DB["submissions"]),
            f"All Submissions in the System ({len(DB['submissions'])})")

    def _show_mine(self):
        subs = get_student_submissions(self.student)
        grp = self.student[7] if len(self.student) > 7 else ""
        self._render_submissions(
            subs,
            f"My Submissions ({len(subs)})  —  Group: "
            f"{format_group_label(grp)}")

    def _clear_display(self):
        for w in self.display_area.winfo_children():
            w.destroy()

    def _render_submissions(self, subs, title):
        self._clear_display()
        tk.Label(self.display_area, text=title, bg=self.T["bg"],
                 fg=self.T["text"],
                 font=("Segoe UI", 12, "bold")).pack(
                     anchor="w", pady=(0, 8))

        if not subs:
            tk.Label(self.display_area, text="No submissions found.",
                     bg=self.T["bg"], fg=self.T["muted"],
                     font=("Segoe UI", 11)).pack(anchor="w", pady=10)
            return

        student_map = {s[0]: s for s in DB["students"] if s}
        group_map = {s[0]: (s[7] if len(s) > 7 else "")
                     for s in DB["students"] if s}

        for s in subs:
            sid = s[0] if len(s) > 0 else ""
            report = s[1] if len(s) > 1 else ""
            sdate = s[2] if len(s) > 2 else ""
            status = s[3] if len(s) > 3 else ""
            remarks = s[4] if len(s) > 4 else ""
            pid = s[5] if len(s) > 5 else ""
            stud_id = s[6] if len(s) > 6 else ""

            project = find_project_by_id(pid) if pid else None
            stud = student_map.get(stud_id)
            stud_name = stud[1] if stud else "(unknown)"
            gid = group_map.get(stud_id, "")

            card = tk.Frame(self.display_area, bg=WHITE,
                            highlightthickness=1,
                            highlightbackground=self.T["border"])
            card.pack(fill="x", pady=4)

            hdr = tk.Frame(card, bg="#f8fafc")
            hdr.pack(fill="x")
            tk.Label(hdr, text=f"Submission {sid}", bg="#f8fafc",
                     fg=self.T["text"],
                     font=("Segoe UI", 11, "bold")).pack(
                         side="left", padx=12, pady=6)
            status_color = {"Approved": C_GREEN, "Rejected": C_RED,
                            "Submitted": C_BLUE, "Reviewed": C_PURPLE,
                            "Draft": C_YELLOW}.get(status, C_ORANGE)
            tk.Label(hdr, text=status, bg=status_color, fg=WHITE,
                     font=("Segoe UI", 9, "bold"), padx=8,
                     pady=2).pack(side="right", padx=12, pady=6)

            body = tk.Frame(card, bg=WHITE)
            body.pack(fill="x", padx=12, pady=(6, 10))

            tk.Label(body,
                     text=f"Submitted by: {stud_name} ({stud_id})  "
                          f"—  Group: {format_group_label(gid)}",
                     bg=WHITE, fg=C_GREEN,
                     font=("Segoe UI", 10, "bold")).pack(
                         anchor="w", pady=(0, 4))

            tk.Label(body, text="Submission Fields",
                     bg=WHITE, fg=C_ORANGE,
                     font=("Segoe UI", 10, "bold")).pack(
                         anchor="w", pady=(0, 4))

            for lbl, val in [
                ("Submission ID", sid),
                ("Report File", report),
                ("Submission Date", sdate),
                ("Status", status),
                ("Remarks", remarks),
                ("Project ID", pid),
                ("Student ID", stud_id),
            ]:
                row = tk.Frame(body, bg=WHITE)
                row.pack(fill="x", pady=1)
                tk.Label(row, text=f"{lbl}:", bg=WHITE,
                         fg=self.T["muted"],
                         font=("Segoe UI", 9, "bold"),
                         width=18, anchor="w").pack(side="left")
                tk.Label(row, text=str(val) if val else "—",
                         bg=WHITE, fg=self.T["text"],
                         font=("Segoe UI", 9), anchor="w",
                         wraplength=650,
                         justify="left").pack(side="left")

            if project:
                tk.Frame(body, bg="#e2e8f0", height=1).pack(
                    fill="x", pady=6)
                tk.Label(body, text="Related Project",
                         bg=WHITE, fg=C_BLUE,
                         font=("Segoe UI", 10, "bold")).pack(
                             anchor="w", pady=(0, 4))
                proj_fields = [
                    ("Project ID", project[0]),
                    ("Project Title",
                     project[1] if len(project) > 1 else ""),
                    ("Description",
                     project[2] if len(project) > 2 else ""),
                    ("Start Date",
                     project[3] if len(project) > 3 else ""),
                    ("End Date",
                     project[4] if len(project) > 4 else ""),
                    ("Project Status",
                     project[5] if len(project) > 5 else ""),
                    ("Project Remarks",
                     project[6] if len(project) > 6 else ""),
                ]
                if len(project) > 7 and project[7]:
                    sup = find_supervisor_by_id(project[7])
                    proj_fields.append(
                        ("Supervisor",
                         f"{sup[1]} ({project[7]})" if sup
                         else project[7]))
                for lbl, val in proj_fields:
                    row = tk.Frame(body, bg=WHITE)
                    row.pack(fill="x", pady=1)
                    tk.Label(row, text=f"{lbl}:", bg=WHITE,
                             fg=self.T["muted"],
                             font=("Segoe UI", 9, "bold"),
                             width=18, anchor="w").pack(side="left")
                    tk.Label(row, text=str(val) if val else "—",
                             bg=WHITE, fg=self.T["text"],
                             font=("Segoe UI", 9), anchor="w",
                             wraplength=650,
                             justify="left").pack(side="left")

            reviews_on_sub = [r for r in DB["reviews"]
                              if len(r) > 4 and r[4] == sid]
            if reviews_on_sub:
                tk.Frame(body, bg="#e2e8f0", height=1).pack(
                    fill="x", pady=6)
                tk.Label(body,
                         text=f"Reviews on this submission "
                              f"({len(reviews_on_sub)})",
                         bg=WHITE, fg=C_PURPLE,
                         font=("Segoe UI", 10, "bold")).pack(
                             anchor="w", pady=(0, 4))
                for r in reviews_on_sub:
                    rrow = tk.Frame(body, bg="#faf5ff",
                                    highlightthickness=1,
                                    highlightbackground="#e9d5ff")
                    rrow.pack(fill="x", pady=2)
                    rid = r[0]
                    feedback = r[1] if len(r) > 1 else ""
                    rating = r[2] if len(r) > 2 else ""
                    rdate = r[3] if len(r) > 3 else ""
                    sup_id = r[5] if len(r) > 5 else ""
                    sup = find_supervisor_by_id(sup_id)
                    sup_name = sup[1] if sup else sup_id
                    tk.Label(rrow,
                             text=f"★ {rating}  |  {rid}  |  "
                                  f"{rdate}  |  {sup_name}",
                             bg="#faf5ff", fg=self.T["text"],
                             font=("Segoe UI", 9, "bold"),
                             anchor="w").pack(fill="x", padx=8,
                                              pady=(4, 0))
                    tk.Label(rrow, text=feedback, bg="#faf5ff",
                             fg=self.T["text"], font=("Segoe UI", 9),
                             anchor="w", wraplength=620,
                             justify="left").pack(fill="x", padx=8,
                                                  pady=(0, 4))

    def _msg_page(self, msg):
        card = tk.Frame(self, bg=WHITE, highlightthickness=1,
                        highlightbackground=self.T["border"])
        card.pack(fill="both", expand=True, padx=20, pady=20)
        tk.Label(card, text=msg, bg=WHITE, fg=self.T["muted"],
                 font=("Segoe UI", 12)).pack(pady=60)


class StudentReviewPage(tk.Frame):
    def __init__(self, parent, username):
        self.T = THEMES["reviews"]
        super().__init__(parent, bg=self.T["bg"])
        self.username = username
        self.student = find_student_by_name(username)

        top = tk.Frame(self, bg=self.T["bg"])
        top.pack(fill="x", padx=20, pady=(20, 6))
        tk.Label(top, text="REVIEW", font=("Segoe UI", 18, "bold"),
                 bg=self.T["bg"], fg=self.T["text"]).pack(side="left")
        button(top, "↻ Refresh", C_INDIGO, width=10,
               cmd=self._show_mine).pack(side="right")

        tk.Label(self,
                 text=f"Reviews written by supervisors for: {username}",
                 bg=self.T["bg"], fg=self.T["muted"],
                 font=("Segoe UI", 11)).pack(padx=25, anchor="w")

        if not self.student:
            self._msg_page("Student record not found.")
            return

        grp_id = self.student[7] if len(self.student) > 7 else ""

        self.main_canvas = tk.Canvas(self, bg=self.T["bg"],
                                     highlightthickness=0)
        sb = ttk.Scrollbar(self, orient="vertical",
                           command=self.main_canvas.yview)
        self.main_canvas.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        self.main_canvas.pack(side="left", fill="both", expand=True,
                              padx=20, pady=(6, 15))

        self.main_inner = tk.Frame(self.main_canvas, bg=self.T["bg"])
        self.main_canvas.create_window((0, 0), window=self.main_inner,
                                       anchor="nw")
        self.main_inner.bind(
            "<Configure>",
            lambda e: self.main_canvas.configure(
                scrollregion=self.main_canvas.bbox("all")))

        check_card = tk.Frame(self.main_inner, bg=WHITE,
                              highlightthickness=1,
                              highlightbackground=self.T["border"])
        check_card.pack(fill="x", pady=(0, 8))
        tk.Frame(check_card, bg=C_INDIGO, height=5).pack(fill="x")
        tk.Label(check_card,
                 text="🔍 Check Reviews by Group or Student",
                 bg=WHITE, fg=self.T["text"],
                 font=("Segoe UI", 12, "bold")).pack(
                     anchor="w", padx=15, pady=(10, 6))

        check_row = tk.Frame(check_card, bg=WHITE)
        check_row.pack(padx=15, pady=(0, 4), anchor="w")

        tk.Label(check_row, text="Search:", bg=WHITE,
                 fg=self.T["text"], font=("Segoe UI", 9, "bold"),
                 width=10, anchor="w").pack(side="left")
        self.check_input = tk.Entry(check_row, width=30,
                                    font=("Segoe UI", 10), bd=1,
                                    relief="solid")
        self.check_input.pack(side="left", padx=5, ipady=3)
        self.check_input.insert(0, format_group_label(grp_id))
        self.check_input.bind("<Return>", lambda e: self._do_check())

        button(check_row, "Check", C_INDIGO, width=10,
               cmd=self._do_check).pack(side="left", padx=3)
        button(check_row, "My Reviews", C_GREEN, width=12,
               cmd=self._show_mine).pack(side="left", padx=3)
        button(check_row, "Show All", C_PURPLE, width=10,
               cmd=self._show_all).pack(side="left", padx=3)

        groups_text = "  |  ".join(
            [f"{gid} ({name})" for gid, name in GROUP_NAMES.items()])
        tk.Label(check_card, text=f"Available groups: {groups_text}",
                 bg=WHITE, fg=self.T["muted"],
                 font=("Segoe UI", 8), wraplength=900,
                 justify="left").pack(anchor="w", padx=15, pady=(0, 10))

        self.display_area = tk.Frame(self.main_inner, bg=self.T["bg"])
        self.display_area.pack(fill="both", expand=True, pady=(8, 0))

        self._show_mine()

    def _do_check(self):
        text = self.check_input.get().strip()
        if not text:
            self._show_mine()
            return
        gid = find_group_by_input(text)
        if gid:
            members = get_group_members_by_id(gid)
            sub_ids = []
            for m in members:
                sub_ids.extend([s[0] for s in get_student_submissions(m)])
            reviews = [r for r in DB["reviews"]
                       if len(r) > 4 and r[4] in sub_ids]
            self._render_reviews(
                reviews,
                f"Reviews for {format_group_label(gid)}  "
                f"({len(members)} member(s), {len(reviews)} review(s))")
            return
        student = find_student_by_name(text)
        if student:
            subs = get_student_submissions(student)
            sub_ids = [s[0] for s in subs]
            reviews = [r for r in DB["reviews"]
                       if len(r) > 4 and r[4] in sub_ids]
            grp = student[7] if len(student) > 7 else ""
            self._render_reviews(
                reviews,
                f"Reviews for {student[1]} ({student[0]})  —  "
                f"Group: {format_group_label(grp)}  "
                f"({len(reviews)} review(s))")
            return
        self._clear_display()
        tk.Label(self.display_area,
                 text=f"No group or student found for '{text}'.",
                 bg=self.T["bg"], fg=C_RED,
                 font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=20)

    def _show_all(self):
        self._render_reviews(
            list(DB["reviews"]),
            f"All Reviews in the System ({len(DB['reviews'])})")

    def _show_mine(self):
        reviews = get_group_reviews(self.student)
        grp = self.student[7] if len(self.student) > 7 else ""
        self._render_reviews(
            reviews,
            f"My Reviews ({len(reviews)})  —  Group: "
            f"{format_group_label(grp)}")

    def _clear_display(self):
        for w in self.display_area.winfo_children():
            w.destroy()

    def _render_reviews(self, reviews, title):
        self._clear_display()
        tk.Label(self.display_area, text=title, bg=self.T["bg"],
                 fg=self.T["text"],
                 font=("Segoe UI", 12, "bold")).pack(
                     anchor="w", pady=(0, 8))

        if not reviews:
            tk.Label(self.display_area, text="No reviews found.",
                     bg=self.T["bg"], fg=self.T["muted"],
                     font=("Segoe UI", 11)).pack(anchor="w", pady=10)
            return

        sub_lookup = {s[0]: s for s in DB["submissions"] if s}
        student_lookup = {s[0]: s for s in DB["students"] if s}
        project_lookup = {p[0]: p for p in DB["projects"] if p}

        for r in reviews:
            rid = r[0] if len(r) > 0 else ""
            feedback = r[1] if len(r) > 1 else ""
            rating = r[2] if len(r) > 2 else ""
            rdate = r[3] if len(r) > 3 else ""
            sub_id = r[4] if len(r) > 4 else ""
            sup_id = r[5] if len(r) > 5 else ""

            sub = sub_lookup.get(sub_id)
            student_name = ""
            student_id = ""
            group_label = ""
            project_id = ""
            project_title = ""
            if sub and len(sub) > 6:
                student_id = sub[6]
                stud = student_lookup.get(student_id)
                if stud:
                    student_name = stud[1]
                    gid = stud[7] if len(stud) > 7 else ""
                    group_label = format_group_label(gid)
                if len(sub) > 5:
                    project_id = sub[5]
                    proj = project_lookup.get(project_id)
                    project_title = proj[1] if proj else ""

            sup = find_supervisor_by_id(sup_id)
            sup_name = sup[1] if sup else sup_id

            card = tk.Frame(self.display_area, bg=WHITE,
                            highlightthickness=1,
                            highlightbackground=self.T["border"])
            card.pack(fill="x", pady=6)
            tk.Frame(card, bg=C_PURPLE, height=5).pack(fill="x")

            hdr = tk.Frame(card, bg=WHITE)
            hdr.pack(fill="x", padx=15, pady=(10, 4))
            tk.Label(hdr, text=f"Review {rid}", bg=WHITE,
                     fg=self.T["text"],
                     font=("Segoe UI", 12, "bold")).pack(side="left")
            tk.Label(hdr, text=f"★ {rating}", bg=C_YELLOW, fg=WHITE,
                     font=("Segoe UI", 10, "bold"), padx=8,
                     pady=2).pack(side="right")

            body = tk.Frame(card, bg=WHITE)
            body.pack(fill="x", padx=15, pady=(4, 10))

            tk.Label(body, text="Review Fields",
                     bg=WHITE, fg=C_PURPLE,
                     font=("Segoe UI", 10, "bold")).pack(
                         anchor="w", pady=(0, 4))

            for lbl, val in [
                ("Review ID", rid),
                ("Feedback", feedback),
                ("Rating", rating),
                ("Review Date", rdate),
                ("Submission ID", sub_id),
                ("Supervisor ID", sup_id),
            ]:
                row = tk.Frame(body, bg=WHITE)
                row.pack(fill="x", pady=1)
                tk.Label(row, text=f"{lbl}:", bg=WHITE,
                         fg=self.T["muted"],
                         font=("Segoe UI", 9, "bold"),
                         width=16, anchor="w").pack(side="left")
                tk.Label(row, text=str(val) if val else "—",
                         bg=WHITE, fg=self.T["text"],
                         font=("Segoe UI", 9), anchor="w",
                         wraplength=650,
                         justify="left").pack(side="left")

            tk.Frame(body, bg="#e2e8f0", height=1).pack(
                fill="x", pady=6)
            tk.Label(body, text="Linked Information",
                     bg=WHITE, fg=C_BLUE,
                     font=("Segoe UI", 10, "bold")).pack(
                         anchor="w", pady=(0, 4))

            for lbl, val in [
                ("Supervisor", sup_name),
                ("Student", student_name or "—"),
                ("Student ID", student_id or "—"),
                ("Group", group_label or "—"),
                ("Project ID", project_id or "—"),
                ("Project Title", project_title or "—"),
            ]:
                row = tk.Frame(body, bg=WHITE)
                row.pack(fill="x", pady=1)
                tk.Label(row, text=f"{lbl}:", bg=WHITE,
                         fg=self.T["muted"],
                         font=("Segoe UI", 9, "bold"),
                         width=16, anchor="w").pack(side="left")
                tk.Label(row, text=str(val) if val else "—",
                         bg=WHITE, fg=self.T["text"],
                         font=("Segoe UI", 9), anchor="w",
                         wraplength=650,
                         justify="left").pack(side="left")

    def _msg_page(self, msg):
        card = tk.Frame(self, bg=WHITE, highlightthickness=1,
                        highlightbackground=self.T["border"])
        card.pack(fill="both", expand=True, padx=20, pady=20)
        tk.Label(card, text=msg, bg=WHITE, fg=self.T["muted"],
                 font=("Segoe UI", 12)).pack(pady=60)


class SupervisorStudentsPage(tk.Frame):
    def __init__(self, parent, username):
        self.T = THEMES["students"]
        super().__init__(parent, bg=self.T["bg"])

        tk.Label(self, text="STUDENT", font=("Segoe UI", 18, "bold"),
                 bg=self.T["bg"], fg=self.T["text"]).pack(
                     pady=(20, 6), padx=20, anchor="w")
        tk.Label(self,
                 text=f"All students and their supervisors "
                      f"(your students highlighted) — logged in as: {username}",
                 bg=self.T["bg"], fg=self.T["muted"],
                 font=("Segoe UI", 11)).pack(padx=25, anchor="w")

        sup = find_supervisor_by_name(username)

        canvas = tk.Canvas(self, bg=self.T["bg"], highlightthickness=0)
        sb = ttk.Scrollbar(self, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True, padx=20, pady=15)

        inner = tk.Frame(canvas, bg=self.T["bg"])
        canvas.create_window((0, 0), window=inner, anchor="nw")
        inner.bind("<Configure>",
                   lambda e: canvas.configure(
                       scrollregion=canvas.bbox("all")))

        if sup:
            scard = tk.Frame(inner, bg=WHITE, highlightthickness=1,
                             highlightbackground=self.T["border"])
            scard.pack(fill="x", pady=(0, 12))
            tk.Frame(scard, bg=C_TEAL, height=6).pack(fill="x")
            tk.Label(scard, text="Your Supervisor Information",
                     bg=WHITE, fg=self.T["text"],
                     font=("Segoe UI", 13, "bold")).pack(
                         anchor="w", padx=15, pady=(10, 6))
            for lbl, val in [
                ("SIPID", sup[0]),
                ("Name", sup[1] if len(sup) > 1 else ""),
                ("Department", sup[2] if len(sup) > 2 else ""),
                ("Email", sup[3] if len(sup) > 3 else ""),
                ("Designation", sup[4] if len(sup) > 4 else ""),
            ]:
                row = tk.Frame(scard, bg=WHITE)
                row.pack(fill="x", padx=15, pady=2)
                tk.Label(row, text=f"{lbl}:", bg=WHITE,
                         fg=self.T["muted"],
                         font=("Segoe UI", 9, "bold"), width=14,
                         anchor="w").pack(side="left")
                tk.Label(row, text=str(val), bg=WHITE,
                         fg=self.T["text"], font=("Segoe UI", 9),
                         anchor="w").pack(side="left")
            tk.Frame(scard, bg=WHITE, height=8).pack()

        my_students = get_supervisor_students(sup) if sup else []
        my_ids = set(s[0] for s in my_students)

        tk.Label(inner, text=f"Your Students: {len(my_students)}",
                 bg=self.T["bg"], fg=C_GREEN,
                 font=("Segoe UI", 11, "bold")).pack(anchor="w",
                                                      pady=(0, 8))

        all_groups = get_all_groups()
        if not all_groups:
            tk.Label(inner, text="No students registered yet.",
                     bg=self.T["bg"], fg=self.T["muted"],
                     font=("Segoe UI", 12)).pack(pady=40)
            return

        for grp_name, members in all_groups:
            mine_in_group = [m for m in members if m[0] in my_ids]
            count = len(members)

            gcard = tk.Frame(inner, bg=WHITE,
                             highlightthickness=2 if mine_in_group else 1,
                             highlightbackground=C_GREEN if mine_in_group
                             else self.T["border"])
            gcard.pack(fill="x", pady=8)

            tk.Frame(gcard, bg=C_GREEN if mine_in_group else C_TEAL,
                     height=6).pack(fill="x")

            hdr = tk.Frame(gcard, bg=WHITE)
            hdr.pack(fill="x", padx=15, pady=(10, 6))
            tk.Label(hdr, text=f"Group: {format_group_label(grp_name)}",
                     bg=WHITE, fg=self.T["text"],
                     font=("Segoe UI", 13, "bold")).pack(side="left")
            if mine_in_group:
                tk.Label(hdr, text=f"({len(mine_in_group)} yours)",
                         bg=C_GREEN, fg=WHITE,
                         font=("Segoe UI", 9, "bold"),
                         padx=8, pady=2).pack(side="left", padx=10)
            count_color = C_GREEN if 3 <= count <= 5 else C_RED
            tk.Label(hdr, text=f"{count} member(s)",
                     bg=WHITE, fg=count_color,
                     font=("Segoe UI", 10, "bold")).pack(side="right")

            project = get_group_project(members)
            if project:
                pcard = tk.Frame(gcard, bg="#f8fafc",
                                 highlightthickness=1,
                                 highlightbackground="#e2e8f0")
                pcard.pack(fill="x", padx=15, pady=4)
                tk.Label(pcard, text="Project Information",
                         bg="#f8fafc", fg=C_BLUE,
                         font=("Segoe UI", 10, "bold")).pack(
                             anchor="w", padx=10, pady=(6, 4))

                sup_name = ""
                if len(project) > 7 and project[7]:
                    s = find_supervisor_by_id(project[7])
                    sup_name = s[1] if s else project[7]

                for lbl, val in [
                    ("Project ID", project[0]),
                    ("Title", project[1] if len(project) > 1 else ""),
                    ("Status", project[5] if len(project) > 5 else ""),
                    ("Start", project[3] if len(project) > 3 else ""),
                    ("End", project[4] if len(project) > 4 else ""),
                    ("Supervisor", sup_name or "(none)"),
                ]:
                    row = tk.Frame(pcard, bg="#f8fafc")
                    row.pack(fill="x", padx=10, pady=1)
                    tk.Label(row, text=f"{lbl}:", bg="#f8fafc",
                             fg=self.T["muted"],
                             font=("Segoe UI", 9, "bold"), width=14,
                             anchor="w").pack(side="left")
                    tk.Label(row, text=str(val), bg="#f8fafc",
                             fg=self.T["text"], font=("Segoe UI", 9),
                             anchor="w").pack(side="left")
                tk.Frame(pcard, bg="#f8fafc", height=4).pack()
            else:
                tk.Label(gcard,
                         text="No project assigned to this group.",
                         bg=WHITE, fg=self.T["muted"],
                         font=("Segoe UI", 10)).pack(
                             anchor="w", padx=15, pady=4)

            tk.Label(gcard, text="Students", bg=WHITE, fg=C_GREEN,
                     font=("Segoe UI", 10, "bold")).pack(
                         anchor="w", padx=15, pady=(6, 4))

            for m in members:
                is_mine = m[0] in my_ids
                mrow = tk.Frame(gcard,
                                bg="#f0fdf4" if is_mine else "#f8fafc",
                                highlightthickness=1,
                                highlightbackground=C_GREEN if is_mine
                                else "#e2e8f0")
                mrow.pack(fill="x", padx=15, pady=2)

                proj = get_student_project(m)
                sup_of_student = ""
                if proj and len(proj) > 7 and proj[7]:
                    s = find_supervisor_by_id(proj[7])
                    sup_of_student = s[1] if s else proj[7]

                info = (
                    f"SID: {m[0]}   |   Name: {m[1]}   |   "
                    f"Roll: {m[2] if len(m) > 2 else ''}   |   "
                    f"Dept: {m[3] if len(m) > 3 else ''}   |   "
                    f"Email: {m[4] if len(m) > 4 else ''}   |   "
                    f"Batch: {m[5] if len(m) > 5 else ''}   |   "
                    f"Project: {m[6] if len(m) > 6 and m[6] else '(none)'}   |   "
                    f"Supervisor: {sup_of_student or '(none)'}"
                )
                tk.Label(mrow, text=info,
                         bg="#f0fdf4" if is_mine else "#f8fafc",
                         fg=self.T["text"], font=("Segoe UI", 9),
                         anchor="w", justify="left").pack(
                             fill="x", padx=10, pady=6)
            tk.Frame(gcard, bg=WHITE, height=8).pack()


class SupervisorProjectsFrame(tk.Frame):
    title = "PROJECT MANAGEMENT"
    theme_key = "projects"
    fields_spec = ["Project ID", "Title", "Description", "Start Date",
                   "End Date", "Status", "Remarks", "Supervisor ID"]
    combos = {"Status": ["Planned", "Active", "Completed",
                         "On Hold", "Submitted", "Under Review"]}
    validators = {"Start Date": "date", "End Date": "date"}

    def __init__(self, parent, sup_id=""):
        self.T = THEMES[self.theme_key]
        self.sup_id = sup_id
        super().__init__(parent, bg=self.T["bg"])
        self.fields = {}
        self._build()

    def _build(self):
        T = self.T
        head = tk.Frame(self, bg=WHITE, highlightthickness=1,
                        highlightbackground=T["border"])
        head.pack(fill="x", padx=10, pady=(10, 0))
        tk.Label(head, text=self.title, font=("Segoe UI", 16, "bold"),
                 bg=WHITE, fg=T["text"], pady=10, padx=15).pack(side="left")

        card = tk.Frame(self, bg=WHITE, highlightthickness=1,
                        highlightbackground=T["border"])
        card.pack(fill="x", padx=10, pady=10)

        form = tk.Frame(card, bg=WHITE)
        form.pack(padx=15, pady=12)
        for i, name in enumerate(self.fields_spec):
            tk.Label(form, text=name, width=16, anchor="w", bg=WHITE,
                     fg=T["text"], font=("Segoe UI", 9, "bold")).grid(
                         row=i, column=0, padx=5, pady=3, sticky="w")
            if name in self.combos:
                w = combo(form, self.combos[name])
            else:
                w = entry(form)
            w.grid(row=i, column=1, padx=5, pady=3, ipady=3, sticky="w")
            self.fields[name] = w

        if self.sup_id and "Supervisor ID" in self.fields:
            self.fields["Supervisor ID"].insert(0, self.sup_id)

        bar = tk.Frame(card, bg=WHITE)
        bar.pack(pady=(0, 12))
        for lbl, color, cmd in [
            ("Insert", T["accent"], self.on_insert),
            ("Update", C_INDIGO, self.on_update),
            ("Delete", C_RED, self.on_delete),
            ("Clear", T["muted"], lambda: clear_form(self.fields)),
            ("Auto ID", C_PURPLE, self.on_auto_id),
            ("Show All", C_TEAL, self.on_show_all),
        ]:
            button(bar, lbl, color, cmd=cmd).pack(side="left",
                                                   padx=3, ipady=2)

    def _values(self):
        return [w.get() if isinstance(w, ttk.Combobox)
                else w.get().strip() for w in self.fields.values()]

    def _validate(self):
        for name, val in zip(self.fields_spec, self._values()):
            rule = self.validators.get(name)
            if not rule or not val: continue
            if rule == "date" and not is_date(val):
                messagebox.showerror(
                    "Invalid", f"{name}: use yyyy-mm-dd.")
                return False
        return True

    def _find_idx(self, pid):
        for i, r in enumerate(DB["projects"]):
            if r and r[0] == pid:
                return i
        return -1

    def on_insert(self):
        vals = self._values()
        if not any(vals):
            messagebox.showwarning("Empty", "Fill fields."); return
        if not self._validate(): return
        if self._find_idx(vals[0]) >= 0:
            messagebox.showerror("Duplicate",
                                 f"Project '{vals[0]}' exists.")
            return
        DB["projects"].append(tuple(vals))
        log("INSERT", self.title, vals[1] if len(vals) > 1 else vals[0])
        clear_form(self.fields)
        if self.sup_id:
            self.fields["Supervisor ID"].insert(0, self.sup_id)
        messagebox.showinfo("Inserted", "Project added.")

    def on_update(self):
        pid = self.fields["Project ID"].get().strip()
        if not pid:
            messagebox.showwarning("Missing", "Enter Project ID."); return
        idx = self._find_idx(pid)
        if idx < 0:
            messagebox.showerror("Not Found",
                                 f"Project '{pid}' not found.")
            return
        if not self._validate(): return
        DB["projects"][idx] = tuple(self._values())
        log("UPDATE", self.title, f"Project {pid} updated")
        messagebox.showinfo("Updated", "Project updated.")

    def on_delete(self):
        pid = self.fields["Project ID"].get().strip()
        if not pid:
            messagebox.showwarning("Missing", "Enter Project ID."); return
        idx = self._find_idx(pid)
        if idx < 0:
            messagebox.showerror("Not Found",
                                 f"Project '{pid}' not found.")
            return
        if not messagebox.askyesno("Confirm", "Delete this project?"):
            return
        del DB["projects"][idx]
        log("DELETE", self.title, f"Project {pid} deleted")
        clear_form(self.fields)
        if self.sup_id:
            self.fields["Supervisor ID"].insert(0, self.sup_id)
        messagebox.showinfo("Deleted", "Project deleted.")

    def on_auto_id(self):
        ids = [int(r[0][1:]) for r in DB["projects"]
               if r and r[0].startswith("P") and is_int(r[0][1:])]
        nid = f"P{(max(ids) + 1) if ids else 1:03d}"
        w = self.fields["Project ID"]
        w.delete(0, tk.END); w.insert(0, nid)

    def on_show_all(self):
        show_all_projects_window(self, self.T)


class SupervisorReviewsFrame(tk.Frame):
    title = "REVIEW MANAGEMENT"
    theme_key = "reviews"
    fields_spec = ["Review ID", "Feedback", "Rating", "Review Date",
                   "Submission ID", "Supervisor ID"]
    validators = {"Rating": "num", "Review Date": "date"}

    def __init__(self, parent, sup_id=""):
        self.T = THEMES[self.theme_key]
        self.sup_id = sup_id
        super().__init__(parent, bg=self.T["bg"])
        self.fields = {}
        self._build()

    def _build(self):
        T = self.T
        head = tk.Frame(self, bg=WHITE, highlightthickness=1,
                        highlightbackground=T["border"])
        head.pack(fill="x", padx=10, pady=(10, 0))
        tk.Label(head, text=self.title, font=("Segoe UI", 16, "bold"),
                 bg=WHITE, fg=T["text"], pady=10, padx=15).pack(side="left")

        card = tk.Frame(self, bg=WHITE, highlightthickness=1,
                        highlightbackground=T["border"])
        card.pack(fill="x", padx=10, pady=10)

        my_sub_ids = get_supervisor_student_submission_ids(self.sup_id)

        form = tk.Frame(card, bg=WHITE)
        form.pack(padx=15, pady=12)
        for i, name in enumerate(self.fields_spec):
            tk.Label(form, text=name, width=16, anchor="w", bg=WHITE,
                     fg=T["text"], font=("Segoe UI", 9, "bold")).grid(
                         row=i, column=0, padx=5, pady=3, sticky="w")
            if name == "Submission ID":
                w = combo(form, my_sub_ids)
            else:
                w = entry(form)
            w.grid(row=i, column=1, padx=5, pady=3, ipady=3, sticky="w")
            self.fields[name] = w

        if self.sup_id:
            self.fields["Supervisor ID"].insert(0, self.sup_id)

        bar = tk.Frame(card, bg=WHITE)
        bar.pack(pady=(0, 12))
        for lbl, color, cmd in [
            ("Insert", T["accent"], self.on_insert),
            ("Update", C_INDIGO, self.on_update),
            ("Delete", C_RED, self.on_delete),
            ("Clear", T["muted"], lambda: clear_form(self.fields)),
            ("Auto ID", C_PURPLE, self.on_auto_id),
            ("Show All", C_TEAL, self.on_show_all),
        ]:
            button(bar, lbl, color, cmd=cmd).pack(side="left",
                                                   padx=3, ipady=2)

    def _values(self):
        return [w.get() if isinstance(w, ttk.Combobox)
                else w.get().strip() for w in self.fields.values()]

    def _validate(self):
        for name, val in zip(self.fields_spec, self._values()):
            rule = self.validators.get(name)
            if not rule or not val: continue
            if rule == "date" and not is_date(val):
                messagebox.showerror(
                    "Invalid", f"{name}: use yyyy-mm-dd.")
                return False
            if rule == "num" and not is_num(val):
                messagebox.showerror(
                    "Invalid", f"{name}: must be number.")
                return False
        return True

    def _find_idx(self, rid):
        for i, r in enumerate(DB["reviews"]):
            if r and r[0] == rid:
                return i
        return -1

    def on_insert(self):
        vals = self._values()
        if not any(vals):
            messagebox.showwarning("Empty", "Fill fields."); return
        if not self._validate(): return
        if self._find_idx(vals[0]) >= 0:
            messagebox.showerror("Duplicate",
                                 f"Review '{vals[0]}' exists.")
            return
        DB["reviews"].append(tuple(vals))
        log("INSERT", self.title, f"Review {vals[0]}")
        clear_form(self.fields)
        if self.sup_id:
            self.fields["Supervisor ID"].insert(0, self.sup_id)
        messagebox.showinfo("Inserted", "Review added.")

    def on_update(self):
        rid = self.fields["Review ID"].get().strip()
        if not rid:
            messagebox.showwarning("Missing", "Enter Review ID."); return
        idx = self._find_idx(rid)
        if idx < 0:
            messagebox.showerror("Not Found",
                                 f"Review '{rid}' not found.")
            return
        if not self._validate(): return
        DB["reviews"][idx] = tuple(self._values())
        log("UPDATE", self.title, f"Review {rid} updated")
        messagebox.showinfo("Updated", "Review updated.")

    def on_delete(self):
        rid = self.fields["Review ID"].get().strip()
        if not rid:
            messagebox.showwarning("Missing", "Enter Review ID."); return
        idx = self._find_idx(rid)
        if idx < 0:
            messagebox.showerror("Not Found",
                                 f"Review '{rid}' not found.")
            return
        if not messagebox.askyesno("Confirm", "Delete this review?"):
            return
        del DB["reviews"][idx]
        log("DELETE", self.title, f"Review {rid} deleted")
        clear_form(self.fields)
        if self.sup_id:
            self.fields["Supervisor ID"].insert(0, self.sup_id)
        messagebox.showinfo("Deleted", "Review deleted.")

    def on_auto_id(self):
        ids = [int(r[0][1:]) for r in DB["reviews"]
               if r and r[0].startswith("R") and is_int(r[0][1:])]
        nid = f"R{(max(ids) + 1) if ids else 1:03d}"
        w = self.fields["Review ID"]
        w.delete(0, tk.END); w.insert(0, nid)

    def on_show_all(self):
        show_all_reviews_window(self, self.T)


class MainWindow(tk.Tk):
    def __init__(self, role="Student", username="User"):
        super().__init__()
        self.role = role
        self.username = username
        self.title(f"BIIT FYP Repository - {role}: {username}")
        self.configure(bg=BG)
        _make_fullscreen(self)

        header = tk.Frame(self, bg=SECONDARY, height=72)
        header.pack(fill="x"); header.pack_propagate(False)
        tk.Label(header, text="📚  BIIT FINAL YEAR PROJECT REPOSITORY",
                 font=("Segoe UI", 18, "bold"),
                 bg=SECONDARY, fg=WHITE).pack(side="left",
                                               padx=20, pady=15)
        tk.Label(header,
                 text=f"{role}: {username}  |  HASSAN MAHMOOD  |  MUAVIA ABBASI  |  BSAI-6A",
                 font=("Segoe UI", 10), bg=SECONDARY,
                 fg="#94a3b8").pack(side="right", padx=20)

        body = tk.Frame(self, bg=BG); body.pack(fill="both", expand=True)

        sidebar_outer = tk.Frame(body, bg=SIDEBAR, width=220)
        sidebar_outer.pack(side="left", fill="y")
        sidebar_outer.pack_propagate(False)

        sb_canvas = tk.Canvas(sidebar_outer, bg=SIDEBAR,
                              highlightthickness=0, width=205)
        sb_scroll = ttk.Scrollbar(sidebar_outer, orient="vertical",
                                  command=sb_canvas.yview)
        sb_canvas.configure(yscrollcommand=sb_scroll.set)
        sb_scroll.pack(side="right", fill="y")
        sb_canvas.pack(side="left", fill="both", expand=True)

        self.sidebar = tk.Frame(sb_canvas, bg=SIDEBAR)
        sb_canvas.create_window((0, 0), window=self.sidebar, anchor="nw")

        def _on_sidebar_config(event):
            sb_canvas.configure(scrollregion=sb_canvas.bbox("all"))
            sb_canvas.itemconfig(
                sb_canvas.find_all()[0],
                width=sb_canvas.winfo_width())
        self.sidebar.bind("<Configure>", _on_sidebar_config)
        sb_canvas.bind(
            "<Configure>",
            lambda e: sb_canvas.itemconfig(
                sb_canvas.find_all()[0], width=e.width))

        def _on_wheel(event):
            sb_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
        sb_canvas.bind_all("<MouseWheel>", _on_wheel)

        self.content = tk.Frame(body, bg=BG)
        self.content.pack(side="right", fill="both", expand=True)

        u = username
        sup = find_supervisor_by_name(username) if role == "Supervisor" else None
        sup_id = sup[0] if sup else ""

        if role == "Student":
            menu = [
                ("Dashboard",   DashboardFrame),
                ("Project",     lambda p, x=u: StudentProjectPage(p, x)),
                ("Submission",  lambda p, x=u: StudentSubmissionPage(p, x)),
                ("Review",      lambda p, x=u: StudentReviewPage(p, x)),
                ("Repository",  RepositoryFrame),
                ("Analytics",   AnalyticsFrame),
                ("Reports",     ReportsFrame),
            ]
        else:
            menu = [
                ("Dashboard",    DashboardFrame),
                ("Student",      lambda p, x=u: SupervisorStudentsPage(p, x)),
                ("Projects",     lambda p, s=sup_id: SupervisorProjectsFrame(p, s)),
                ("Reviews",      lambda p, s=sup_id: SupervisorReviewsFrame(p, s)),
                ("Repository",   RepositoryFrame),
                ("Analytics",    AnalyticsFrame),
                ("Reports",      ReportsFrame),
                ("Activity Log", ActivityLogFrame),
            ]

        tk.Label(self.sidebar, text="NAVIGATION", bg=SIDEBAR, fg="#94a3b8",
                 font=("Segoe UI", 9, "bold"), pady=15).pack(fill="x")

        for label, cls in menu:
            b = tk.Button(self.sidebar, text="  " + label, bg=SIDEBAR,
                          fg=WHITE, font=("Segoe UI", 10), anchor="w",
                          padx=15, relief="flat", bd=0, cursor="hand2",
                          activebackground=SIDEBAR_H,
                          activeforeground=WHITE,
                          command=lambda n=label, c=cls: self.show(n, c))
            b.pack(fill="x", pady=1)

        tk.Frame(self.sidebar, bg=SIDEBAR, height=1).pack(pady=10, fill="x")
        tk.Button(self.sidebar, text="LOGOUT", bg=C_RED, fg=WHITE,
                  font=("Segoe UI", 10, "bold"), relief="flat", bd=0,
                  cursor="hand2", activebackground="#b91c1c",
                  command=self._logout).pack(fill="x", pady=5,
                                             padx=15, ipady=6)

        tk.Label(self,
            text="BIIT FINAL YEAR PROJECT  |  SUBMITTED TO SIR HAMMAD",
            bg=SECONDARY, fg="#94a3b8", font=("Segoe UI", 9),
            pady=8).pack(fill="x", side="bottom")

        self.show(menu[0][0], menu[0][1])

    def show(self, name, cls):
        for w in self.content.winfo_children():
            w.destroy()
        f = cls(self.content)
        f.pack(fill="both", expand=True)

    def _logout(self):
        if messagebox.askyesno("Logout", "Return to login?"):
            log("LOGOUT", "Auth",
                f"{self.role} {self.username} logged out")
            self.destroy()
            EndingScreen().mainloop()


if __name__ == "__main__":
    SplashScreen().mainloop()