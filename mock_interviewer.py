"""
MOCK INTERVIEWER PRO
A desktop interview-practice application for placements and internships.
Built with Python's standard-library Tkinter only (no HTML/CSS, no extra packages).

Run:
    python mock_interviewer_pro.py
"""

import csv
import json
import random
import time
from datetime import datetime
from pathlib import Path
import tkinter as tk
from tkinter import ttk, messagebox, filedialog

APP_DIR = Path.home() / ".mock_interviewer_pro"
APP_DIR.mkdir(exist_ok=True)
HISTORY_FILE = APP_DIR / "interview_history.json"
BOOKMARK_FILE = APP_DIR / "bookmarks.json"

# Each question has: question, focus points, sample answer framework, difficulty.
QUESTION_BANK = {
    "HR Interview": [
        ("Tell me about yourself.", "Education, skills, projects, career goal", "Present: education and current skills. Past: one useful project or experience. Future: why this role fits your goal.", "Easy"),
        ("What are your strengths?", "Relevant strengths and evidence", "Choose two job-related strengths and give a short example showing each one.", "Easy"),
        ("What is one weakness you are working on?", "Honest weakness, action, progress", "Name a manageable weakness, explain the steps you are taking, and share how you measure improvement.", "Medium"),
        ("Why should we hire you?", "Role requirements, evidence, learning attitude", "Connect two skills to the role, support them with evidence, and explain how you can contribute.", "Medium"),
        ("Where do you see yourself in five years?", "Realistic goals, growth, contribution", "Describe a realistic direction, skills you want to develop, and how you hope to contribute.", "Easy"),
        ("Describe a challenge you faced and how you handled it.", "Situation, task, action, result (STAR)", "Use STAR: explain the situation, your responsibility, the actions you took, and the outcome.", "Medium"),
        ("How do you work in a team?", "Communication, responsibility, example", "Explain how you listen, divide work, handle disagreements, and contribute to a shared result.", "Easy"),
        ("How do you handle pressure or tight deadlines?", "Prioritization, planning, communication", "Explain how you break work into tasks, prioritize, communicate risks, and review progress.", "Medium"),
        ("Do you have any questions for us?", "Thoughtful questions about role and team", "Ask about success expectations, team collaboration, mentorship, or learning opportunities.", "Easy"),
        ("Tell me about a mistake and what you learned.", "Accountability, correction, learning", "Own the mistake, explain how you corrected it, and describe the process you changed afterward.", "Medium"),
    ],
    "Python Developer": [
        ("What are the main features of Python?", "Readable syntax, interpreted, dynamic typing, libraries", "Explain Python's readable syntax, dynamic typing, interpreted execution, and ecosystem.", "Easy"),
        ("What is the difference between a list and a tuple?", "Mutability, syntax, use cases", "A list is mutable and uses square brackets; a tuple is immutable and uses parentheses.", "Easy"),
        ("What is a dictionary in Python?", "Key-value pairs, unique keys, lookup", "A dictionary stores key-value pairs and supports lookup by key.", "Easy"),
        ("What is a function? How do you define one?", "Reusable block, def, parameters, return", "A function is reusable code defined with def; it can accept parameters and return a value.", "Easy"),
        ("What is exception handling?", "try, except, else, finally", "Use try for risky code, except to handle errors, else for success, and finally for cleanup.", "Medium"),
        ("What is the difference between == and is?", "Value equality versus object identity", "== compares values; is checks whether two references point to the same object.", "Medium"),
        ("What are Python modules and packages?", "Reusable files, imports, package organization", "A module is a Python file; a package organizes related modules.", "Medium"),
        ("Explain object-oriented programming in Python.", "Classes, objects, inheritance, encapsulation, polymorphism", "Describe classes and objects, then explain inheritance, encapsulation, and polymorphism with examples.", "Medium"),
        ("What is list comprehension?", "Compact list creation, expression, iteration, condition", "It creates a list in a concise expression, optionally filtering items with a condition.", "Medium"),
        ("What is the difference between append() and extend()?", "Single item versus iterable elements", "append adds its argument as one item; extend adds elements from an iterable.", "Medium"),
    ],
    "Java Developer": [
        ("What are the main features of Java?", "Object-oriented, portable, robust, secure", "Discuss object-oriented design, platform independence through bytecode, robustness, and libraries.", "Easy"),
        ("What is the difference between JDK, JRE, and JVM?", "Development tools, runtime, virtual machine", "JDK contains development tools, JRE provides runtime components, and JVM executes bytecode.", "Medium"),
        ("What is a class and an object?", "Blueprint, instance, state, behavior", "A class defines fields and methods; an object is an instance with state and behavior.", "Easy"),
        ("What is inheritance?", "Parent-child relationship, reuse, extends", "Inheritance lets a class reuse and specialize members of another class.", "Easy"),
        ("What is method overloading?", "Same method name, different parameter lists", "Overloading uses the same method name with different parameter lists in one class.", "Medium"),
        ("What is the difference between == and equals()?", "Reference comparison and logical equality", "For objects, == checks reference identity; equals() can compare logical content.", "Medium"),
        ("What is an exception?", "Unexpected event, handling, checked/unchecked", "An exception interrupts normal flow and can be handled using try/catch/finally.", "Easy"),
        ("What is an interface?", "Contract, implementation, abstraction", "An interface defines a contract that implementing classes agree to provide.", "Medium"),
        ("What is the difference between ArrayList and LinkedList?", "Underlying structure, access, insertion trade-offs", "ArrayList uses a resizable array; LinkedList uses linked nodes. Explain access and insertion trade-offs.", "Hard"),
    ],
    "Web Developer": [
        ("What happens when you enter a URL in a browser?", "DNS, connection, HTTP request, response, rendering", "Describe DNS lookup, connection setup, request/response, and browser rendering at a high level.", "Medium"),
        ("What is the difference between frontend and backend?", "User interface versus server-side logic", "Frontend handles the user-facing experience; backend handles server logic, data, and APIs.", "Easy"),
        ("What is an API?", "Contract, endpoints, request, response", "An API defines how software components communicate through agreed requests and responses.", "Easy"),
        ("What is responsive design?", "Flexible layouts, screen sizes, usability", "Explain how layouts and content adapt to different screen sizes and input methods.", "Easy"),
        ("What is the purpose of a database?", "Store, organize, retrieve, protect data", "A database stores structured information and supports reliable querying and updates.", "Easy"),
        ("What is version control?", "Track changes, collaboration, history", "Version control records changes, supports collaboration, and allows earlier versions to be restored.", "Easy"),
        ("What is the difference between GET and POST?", "Retrieval versus submission, request semantics", "GET is generally used to retrieve a resource; POST submits data for processing or creation.", "Medium"),
        ("How would you debug a website issue?", "Reproduce, inspect, isolate, fix, retest", "Reproduce the issue, inspect console/network output, isolate the cause, fix it, and retest.", "Medium"),
        ("What is the difference between SQL and NoSQL databases?", "Relational tables versus varied data models", "Compare relational schemas and SQL querying with document, key-value, or other NoSQL models.", "Medium"),
    ],
    "General Placement": [
        ("Explain a project you have completed.", "Problem, role, tools, implementation, result", "Explain the problem, your contribution, technology used, key challenge, and measurable result.", "Easy"),
        ("Which technical skill are you most confident in?", "Skill, evidence, practical example", "Name the skill, explain your level honestly, and give a project or task where you used it.", "Easy"),
        ("What is an algorithm?", "Finite steps, input, processing, output", "An algorithm is a finite, ordered set of steps used to solve a problem.", "Easy"),
        ("What is the difference between a compiler and an interpreter?", "Translation and execution approach", "Explain how a compiler translates a program and how an interpreter executes instructions.", "Medium"),
        ("What is a database primary key?", "Unique identification, non-null, row", "A primary key uniquely identifies each row in a table.", "Easy"),
        ("How do you learn a new technology?", "Documentation, practice, projects, feedback", "Describe a cycle of reading documentation, building a small example, debugging, and applying it.", "Easy"),
        ("Tell me about a time you worked under a deadline.", "Planning, priorities, communication, result", "Use STAR and emphasize prioritization, progress updates, and delivery.", "Medium"),
        ("Why are you interested in this internship or placement?", "Interest, skills, learning, contribution", "Connect your interests and current skills to the role and explain what you hope to contribute and learn.", "Easy"),
        ("How would you approach solving an unfamiliar problem?", "Clarify, break down, research, test", "Clarify the goal, split the problem, investigate options, test a solution, and review the result.", "Medium"),
    ],
    "Aptitude & Problem Solving": [
        ("A train travels 120 km in 2 hours. What is its average speed?", "Speed = distance / time", "Average speed = 120 / 2 = 60 km/h. Include the formula and units.", "Easy"),
        ("What comes next: 2, 6, 12, 20, 30, ...?", "Differences are 4, 6, 8, 10", "The differences increase by 2, so the next difference is 12 and the next term is 42.", "Medium"),
        ("How would you find the largest number in a list?", "Initialize maximum, iterate, compare", "Set the first item as maximum, scan the remaining items, and update the maximum when needed.", "Easy"),
        ("What is the purpose of time complexity?", "Growth of running time with input size", "It describes how an algorithm's work grows as input size increases, often using Big-O notation.", "Medium"),
        ("A product costs 800 and has a 10% discount. What is the sale price?", "Calculate discount and subtract", "10% of 800 is 80; sale price is 800 - 80 = 720.", "Easy"),
    ],
}

def load_json(path, default):
    try:
        if path.exists():
            return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        pass
    return default

def save_json(path, data):
    try:
        path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
        return True
    except OSError as exc:
        messagebox.showerror("Save error", f"Could not save data:\n{exc}")
        return False


class MockInterviewerPro:
    BG = "#f3f6fc"
    NAVY = "#17233f"
    BLUE = "#3458d4"
    BLUE_DARK = "#2847b5"
    TEXT = "#24324b"
    MUTED = "#6c7890"
    WHITE = "#ffffff"
    GREEN = "#16845b"
    ORANGE = "#b86a12"
    RED = "#c43d4b"
    BORDER = "#e1e7f0"

    def __init__(self, root):
        self.root = root
        self.root.title("Mock Interviewer Pro | Placement & Internship Coach")
        self.root.geometry("1120x760")
        self.root.minsize(920, 650)
        self.root.configure(bg=self.BG)

        self.style = ttk.Style()
        try:
            self.style.theme_use("clam")
        except tk.TclError:
            pass
        self.style.configure("TCombobox", padding=7, font=("Segoe UI", 10))
        self.style.configure("Treeview", font=("Segoe UI", 9), rowheight=28)
        self.style.configure("Treeview.Heading", font=("Segoe UI", 9, "bold"))
        self.style.configure("Horizontal.TProgressbar", troughcolor="#e4eaf5",
                             background=self.BLUE, bordercolor="#e4eaf5", lightcolor=self.BLUE,
                             darkcolor=self.BLUE)

        self.history = load_json(HISTORY_FILE, [])
        self.bookmarks = load_json(BOOKMARK_FILE, [])
        self.name_var = tk.StringVar()
        self.goal_var = tk.StringVar(value="Placement")
        self.category_var = tk.StringVar(value="General Placement")
        self.difficulty_var = tk.StringVar(value="All levels")
        self.count_var = tk.StringVar(value="6")
        self.timer_enabled = tk.BooleanVar(value=True)
        self.hints_enabled = tk.BooleanVar(value=True)

        self.session_questions = []
        self.session_answers = []
        self.session_notes = []
        self.session_scores = []
        self.current_index = 0
        self.session_start = None
        self.question_start = None
        self.question_seconds = 0
        self.elapsed_before_pause = 0
        self.paused = False
        self.timer_job = None
        self.answer_widget = None
        self.notes_widget = None
        self.current_page = "home"
        self.last_result = None

        self.build_shell()
        self.show_home()

    # ---------- Shared UI ----------
    def build_shell(self):
        self.sidebar = tk.Frame(self.root, bg=self.NAVY, width=220)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        tk.Label(self.sidebar, text="✦  INTERVIEW PRO", bg=self.NAVY, fg="#aebeff",
                 font=("Segoe UI", 12, "bold")).pack(anchor="w", padx=20, pady=(25, 3))
        tk.Label(self.sidebar, text="PLACEMENT & INTERNSHIP", bg=self.NAVY, fg="#8190ad",
                 font=("Segoe UI", 8, "bold")).pack(anchor="w", padx=20, pady=(0, 25))

        self.nav_buttons = {}
        for key, label in [
            ("home", "⌂   Dashboard"),
            ("practice", "▣   New Interview"),
            ("bank", "☷   Question Bank"),
            ("history", "◷   My Progress"),
            ("bookmarks", "☆   Saved Questions"),
        ]:
            btn = tk.Button(self.sidebar, text=label, anchor="w", command=lambda k=key: self.navigate(k),
                            bg=self.NAVY, fg="#d7deed", activebackground="#2b3a5b",
                            activeforeground="white", relief="flat", bd=0,
                            font=("Segoe UI", 10), padx=20, pady=13, cursor="hand2")
            btn.pack(fill="x", padx=8, pady=2)
            self.nav_buttons[key] = btn

        tk.Frame(self.sidebar, bg="#34415d", height=1).pack(fill="x", padx=18, pady=22)
        tk.Label(self.sidebar, text="PRACTICE TIP", bg=self.NAVY, fg="#91a8ff",
                 font=("Segoe UI", 8, "bold")).pack(anchor="w", padx=20)
        tk.Label(self.sidebar, text="Use specific examples.\nFor experience questions,\ntry the STAR method.",
                 bg=self.NAVY, fg="#c4cde0", justify="left",
                 font=("Segoe UI", 9), wraplength=175).pack(anchor="w", padx=20, pady=9)
        tk.Label(self.sidebar, text="Your data stays on this PC.", bg=self.NAVY, fg="#8190ad",
                 font=("Segoe UI", 8)).pack(side="bottom", anchor="w", padx=20, pady=18)

        self.main = tk.Frame(self.root, bg=self.BG)
        self.main.pack(side="left", fill="both", expand=True)
        self.content = tk.Frame(self.main, bg=self.BG)
        self.content.pack(fill="both", expand=True)

    def navigate(self, page):
        if self.current_page == "interview" and page != "interview":
            if not messagebox.askyesno("Leave interview?", "Your current interview will be stopped. Leave this screen?"):
                return
            self.stop_timer()
            self.paused = True
        if page == "home":
            self.show_home()
        elif page == "practice":
            self.show_setup()
        elif page == "bank":
            self.show_bank()
        elif page == "history":
            self.show_history()
        elif page == "bookmarks":
            self.show_bookmarks()

    def clear_content(self):
        for child in self.content.winfo_children():
            child.destroy()

    def set_active_nav(self, page):
        for key, btn in self.nav_buttons.items():
            btn.configure(bg="#2b3d68" if key == page else self.NAVY,
                          fg="white" if key == page else "#d7deed")

    def page_header(self, title, subtitle, page):
        self.current_page = page
        self.set_active_nav(page if page in self.nav_buttons else "")
        head = tk.Frame(self.content, bg=self.BG, padx=30, pady=23)
        head.pack(fill="x")
        tk.Label(head, text=title, bg=self.BG, fg=self.NAVY,
                 font=("Segoe UI", 22, "bold")).pack(anchor="w")
        tk.Label(head, text=subtitle, bg=self.BG, fg=self.MUTED,
                 font=("Segoe UI", 10)).pack(anchor="w", pady=(4, 0))
        return head

    def card(self, parent, padx=20, pady=18):
        return tk.Frame(parent, bg=self.WHITE, padx=padx, pady=pady,
                        highlightbackground=self.BORDER, highlightthickness=1)

    def label(self, parent, text, size=10, color=None, bold=False, **kwargs):
        return tk.Label(parent, text=text, bg=kwargs.pop("bg", self.WHITE),
                        fg=color or self.TEXT, font=("Segoe UI", size, "bold" if bold else "normal"),
                        **kwargs)

    def button(self, parent, text, command, primary=True, **kwargs):
        color = kwargs.pop("color", self.BLUE if primary else "#e9eef8")
        fg = kwargs.pop("fg", "white" if primary else self.TEXT)
        return tk.Button(parent, text=text, command=command, bg=color, fg=fg,
                         activebackground=self.BLUE_DARK if primary else "#dce4f2",
                         activeforeground="white" if primary else self.TEXT,
                         relief="flat", bd=0, font=("Segoe UI", 9, "bold"),
                         padx=14, pady=10, cursor="hand2", **kwargs)

    def field_label(self, parent, text):
        self.label(parent, text, 9, self.MUTED, True).pack(anchor="w", pady=(12, 5))

    # ---------- Dashboard ----------
    def show_home(self):
        self.clear_content()
        self.page_header("Your interview practice hub", "Build confidence one question at a time.", "home")
        wrap = tk.Frame(self.content, bg=self.BG, padx=30)
        wrap.pack(fill="both", expand=True)

        hero = tk.Frame(wrap, bg=self.NAVY, padx=26, pady=24)
        hero.pack(fill="x")
        left = tk.Frame(hero, bg=self.NAVY)
        left.pack(side="left", fill="both", expand=True)
        tk.Label(left, text="READY FOR YOUR NEXT OPPORTUNITY?", bg=self.NAVY, fg="#aebeff",
                 font=("Segoe UI", 9, "bold")).pack(anchor="w")
        tk.Label(left, text="Practice. Improve. Get hired.", bg=self.NAVY, fg="white",
                 font=("Segoe UI", 21, "bold")).pack(anchor="w", pady=(8, 5))
        tk.Label(left, text="Take a realistic practice session for placements and internships.",
                 bg=self.NAVY, fg="#d0d8e9", font=("Segoe UI", 9)).pack(anchor="w")
        self.button(hero, "Start an interview  →", self.show_setup).pack(side="right", padx=(10, 0))

        total_sessions = len(self.history)
        avg = round(sum(item.get("percentage", 0) for item in self.history) / total_sessions) if total_sessions else 0
        best = max((item.get("percentage", 0) for item in self.history), default=0)
        stats = tk.Frame(wrap, bg=self.BG)
        stats.pack(fill="x", pady=17)
        for title, value, detail in [
            ("Completed sessions", str(total_sessions), "Practice sessions saved"),
            ("Average score", f"{avg}%", "Across completed sessions"),
            ("Personal best", f"{best}%", "Your highest session score"),
        ]:
            tile = self.card(stats, 16, 15)
            tile.pack(side="left", fill="both", expand=True, padx=(0, 12))
            self.label(tile, title, 9, self.MUTED, True).pack(anchor="w")
            self.label(tile, value, 23, self.BLUE, True).pack(anchor="w", pady=3)
            self.label(tile, detail, 8, self.MUTED).pack(anchor="w")

        lower = tk.Frame(wrap, bg=self.BG)
        lower.pack(fill="both", expand=True)
        left_card = self.card(lower, 18, 16)
        left_card.pack(side="left", fill="both", expand=True, padx=(0, 12))
        self.label(left_card, "Choose your preparation track", 12, self.NAVY, True).pack(anchor="w")
        for icon, title, desc in [
            ("01", "HR & communication", "Introduce yourself, teamwork, strengths and behavioral questions."),
            ("02", "Technical interviews", "Practice Python, Java, Web Development and fundamentals."),
            ("03", "Aptitude & problem solving", "Sharpen logic, basic mathematics and algorithm thinking."),
        ]:
            row = tk.Frame(left_card, bg=self.WHITE)
            row.pack(fill="x", pady=(14, 0))
            self.label(row, icon, 10, self.BLUE, True).pack(side="left", padx=(0, 12))
            details = tk.Frame(row, bg=self.WHITE)
            details.pack(side="left", fill="x", expand=True)
            self.label(details, title, 10, self.TEXT, True).pack(anchor="w")
            self.label(details, desc, 8, self.MUTED, wraplength=430, justify="left").pack(anchor="w", pady=(2, 0))

        right_card = self.card(lower, 18, 16)
        right_card.pack(side="left", fill="both", expand=True)
        self.label(right_card, "Quick interview tips", 12, self.NAVY, True).pack(anchor="w")
        tips = [
            "Keep most answers focused and specific.",
            "Use STAR for behavioral questions.",
            "Explain your own contribution in projects.",
            "If you do not know, explain how you would learn.",
            "Review your feedback after every session.",
        ]
        for tip in tips:
            tk.Label(right_card, text="•  " + tip, bg=self.WHITE, fg=self.MUTED,
                     font=("Segoe UI", 9), wraplength=310, justify="left").pack(anchor="w", pady=(12, 0))

        if self.history:
            recent = self.history[-1]
            self.label(wrap, f"Last session: {recent.get('date', '')}  •  {recent.get('category', '')}  •  {recent.get('percentage', 0)}%",
                       9, self.MUTED).pack(anchor="w", pady=(12, 0))

    # ---------- Setup ----------
    def show_setup(self):
        self.clear_content()
        self.page_header("Set up your mock interview", "Choose a track, difficulty and session length.", "practice")
        outer = tk.Frame(self.content, bg=self.BG, padx=30)
        outer.pack(fill="both", expand=True)
        panel = self.card(outer, 26, 22)
        panel.pack(fill="x", pady=(0, 15))

        self.label(panel, "PERSONALIZE YOUR SESSION", 9, self.BLUE, True).pack(anchor="w")
        self.field_label(panel, "Your name (optional)")
        name = tk.Entry(panel, textvariable=self.name_var, font=("Segoe UI", 10), relief="solid", bd=1)
        name.pack(fill="x", ipady=8)

        self.field_label(panel, "Preparation goal")
        ttk.Combobox(panel, textvariable=self.goal_var, values=["Placement", "Internship"],
                     state="readonly").pack(fill="x")

        self.field_label(panel, "Interview category")
        ttk.Combobox(panel, textvariable=self.category_var, values=list(QUESTION_BANK.keys()),
                     state="readonly").pack(fill="x")

        line = tk.Frame(panel, bg=self.WHITE)
        line.pack(fill="x")
        col1 = tk.Frame(line, bg=self.WHITE)
        col1.pack(side="left", fill="x", expand=True, padx=(0, 12))
        col2 = tk.Frame(line, bg=self.WHITE)
        col2.pack(side="left", fill="x", expand=True)
        self.label(col1, "Difficulty", 9, self.MUTED, True).pack(anchor="w", pady=(14, 5))
        ttk.Combobox(col1, textvariable=self.difficulty_var,
                     values=["All levels", "Easy", "Medium", "Hard"], state="readonly").pack(fill="x")
        self.label(col2, "Number of questions", 9, self.MUTED, True).pack(anchor="w", pady=(14, 5))
        ttk.Combobox(col2, textvariable=self.count_var,
                     values=["5", "6", "8", "10"], state="readonly").pack(fill="x")

        options = tk.Frame(panel, bg=self.WHITE)
        options.pack(fill="x", pady=(17, 0))
        tk.Checkbutton(options, text="Show hints during interview", variable=self.hints_enabled,
                       bg=self.WHITE, fg=self.TEXT, activebackground=self.WHITE,
                       font=("Segoe UI", 9), selectcolor=self.WHITE).pack(side="left")
        tk.Checkbutton(options, text="Enable session timer", variable=self.timer_enabled,
                       bg=self.WHITE, fg=self.TEXT, activebackground=self.WHITE,
                       font=("Segoe UI", 9), selectcolor=self.WHITE).pack(side="left", padx=20)

        self.button(outer, "Begin interview  →", self.start_interview).pack(anchor="w", pady=7)
        self.label(outer, "Your answers and progress are stored locally on this computer only.",
                   8, self.MUTED, wraplength=700).pack(anchor="w", pady=(6, 0))

    # ---------- Interview ----------
    def start_interview(self):
        category = self.category_var.get()
        candidates = QUESTION_BANK.get(category, [])
        if self.difficulty_var.get() != "All levels":
            candidates = [q for q in candidates if q[3] == self.difficulty_var.get()]
        if not candidates:
            messagebox.showwarning("No questions", "No questions are available for this difficulty. Choose another level.")
            return
        count = min(int(self.count_var.get()), len(candidates))
        chosen = random.sample(candidates, count)
        self.session_questions = chosen
        self.session_answers = [""] * count
        self.session_notes = [""] * count
        self.session_scores = [None] * count
        self.current_index = 0
        self.session_start = time.time()
        self.question_start = time.time()
        self.question_seconds = 0
        self.paused = False
        self.show_interview()

    def stop_timer(self):
        if self.timer_job:
            try:
                self.root.after_cancel(self.timer_job)
            except tk.TclError:
                pass
            self.timer_job = None

    def tick(self):
        if self.current_page != "interview" or self.paused:
            return
        if self.timer_enabled.get():
            elapsed = int(time.time() - self.session_start)
            self.timer_label.configure(text=f"SESSION  {elapsed // 60:02d}:{elapsed % 60:02d}")
            q_elapsed = int(time.time() - self.question_start)
            self.question_timer_label.configure(text=f"Question time: {q_elapsed // 60:02d}:{q_elapsed % 60:02d}")
        else:
            self.timer_label.configure(text="TIMER OFF")
            self.question_timer_label.configure(text="Take your time")
        self.timer_job = self.root.after(1000, self.tick)

    def show_interview(self):
        self.stop_timer()
        self.clear_content()
        self.current_page = "interview"
        self.set_active_nav("")
        header = tk.Frame(self.content, bg=self.NAVY, padx=28, pady=15)
        header.pack(fill="x")
        tk.Label(header, text=f"{self.goal_var.get().upper()} PRACTICE  •  {self.category_var.get().upper()}",
                 bg=self.NAVY, fg="#b8c6ff", font=("Segoe UI", 8, "bold")).pack(anchor="w")
        tk.Label(header, text="Interview in progress", bg=self.NAVY, fg="white",
                 font=("Segoe UI", 18, "bold")).pack(anchor="w", pady=(4, 0))
        top = tk.Frame(self.content, bg=self.BG, padx=28, pady=14)
        top.pack(fill="x")
        self.timer_label = tk.Label(top, text="SESSION  00:00", bg=self.BG, fg=self.BLUE,
                                    font=("Segoe UI", 9, "bold"))
        self.timer_label.pack(side="right")
        self.progress_label = tk.Label(top, text="", bg=self.BG, fg=self.MUTED,
                                       font=("Segoe UI", 9, "bold"))
        self.progress_label.pack(side="left")
        self.progress = ttk.Progressbar(self.content, maximum=len(self.session_questions),
                                         value=self.current_index + 1, style="Horizontal.TProgressbar")
        self.progress.pack(fill="x", padx=28)

        area = tk.Frame(self.content, bg=self.BG, padx=28, pady=16)
        area.pack(fill="both", expand=True)
        question_card = self.card(area, 24, 20)
        question_card.pack(fill="x")
        q = self.session_questions[self.current_index]
        tk.Label(question_card, text=f"QUESTION {self.current_index + 1:02d}  /  {len(self.session_questions)}",
                 bg=self.WHITE, fg=self.BLUE, font=("Segoe UI", 9, "bold")).pack(anchor="w")
        tk.Label(question_card, text=q[0], bg=self.WHITE, fg=self.NAVY,
                 font=("Segoe UI", 17, "bold"), wraplength=790, justify="left").pack(anchor="w", pady=(10, 8))
        meta = tk.Frame(question_card, bg=self.WHITE)
        meta.pack(fill="x")
        tk.Label(meta, text=f"Difficulty: {q[3]}", bg="#eef2ff", fg=self.BLUE,
                 font=("Segoe UI", 8, "bold"), padx=9, pady=4).pack(side="left")
        self.question_timer_label = tk.Label(meta, text="Question time: 00:00",
                                             bg=self.WHITE, fg=self.MUTED, font=("Segoe UI", 8))
        self.question_timer_label.pack(side="right")

        if self.hints_enabled.get():
            hint = tk.Frame(area, bg="#fff8e8", padx=14, pady=10)
            hint.pack(fill="x", pady=(10, 0))
            tk.Label(hint, text="THINK ABOUT", bg="#fff8e8", fg=self.ORANGE,
                     font=("Segoe UI", 8, "bold")).pack(anchor="w")
            tk.Label(hint, text=q[1], bg="#fff8e8", fg="#79521e",
                     font=("Segoe UI", 9), wraplength=800, justify="left").pack(anchor="w", pady=(3, 0))

        self.label(area, "YOUR ANSWER", 9, self.MUTED, True, bg=self.BG).pack(anchor="w", pady=(13, 5))
        answer_frame = tk.Frame(area, bg=self.WHITE, highlightbackground=self.BORDER, highlightthickness=1)
        answer_frame.pack(fill="both", expand=True)
        self.answer_widget = tk.Text(answer_frame, height=7, wrap="word", font=("Segoe UI", 10),
                                     padx=13, pady=11, relief="flat", bd=0,
                                     undo=True, maxundo=-1)
        self.answer_widget.pack(fill="both", expand=True)
        self.answer_widget.insert("1.0", self.session_answers[self.current_index])
        self.answer_widget.bind("<KeyRelease>", self.update_word_count)
        self.answer_widget.focus_set()

        info = tk.Frame(area, bg=self.BG)
        info.pack(fill="x", pady=(5, 0))
        self.word_count_label = tk.Label(info, text="", bg=self.BG, fg=self.MUTED,
                                         font=("Segoe UI", 8))
        self.word_count_label.pack(side="left")
        self.update_word_count()

        note_row = tk.Frame(area, bg=self.BG)
        note_row.pack(fill="x", pady=(8, 0))
        self.label(note_row, "PRIVATE NOTES (optional)", 8, self.MUTED, True, bg=self.BG).pack(anchor="w")
        self.notes_widget = tk.Text(note_row, height=2, wrap="word", font=("Segoe UI", 9),
                                    padx=8, pady=6, relief="solid", bd=1)
        self.notes_widget.pack(fill="x", pady=(4, 0))
        self.notes_widget.insert("1.0", self.session_notes[self.current_index])

        footer = tk.Frame(self.content, bg=self.WHITE, padx=28, pady=12,
                          highlightbackground=self.BORDER, highlightthickness=1)
        footer.pack(fill="x", side="bottom")
        self.button(footer, "← Previous", self.previous_question, primary=False).pack(side="left")
        self.button(footer, "Pause", self.toggle_pause, primary=False).pack(side="left", padx=8)
        self.button(footer, "Skip question", self.skip_question, primary=False).pack(side="left")
        next_text = "Finish & review  ✓" if self.current_index == len(self.session_questions) - 1 else "Save & next  →"
        self.button(footer, next_text, self.next_question).pack(side="right")

        self.progress_label.configure(text=f"Question {self.current_index + 1} of {len(self.session_questions)}")
        self.progress.configure(value=self.current_index + 1)
        self.tick()

    def update_word_count(self, event=None):
        if self.answer_widget and self.answer_widget.winfo_exists():
            words = len(self.answer_widget.get("1.0", "end").split())
            self.word_count_label.configure(text=f"{words} words  •  Suggested: 40–100 words for detailed questions")

    def store_current(self):
        self.session_answers[self.current_index] = self.answer_widget.get("1.0", "end").strip()
        self.session_notes[self.current_index] = self.notes_widget.get("1.0", "end").strip()

    def previous_question(self):
        self.store_current()
        if self.current_index > 0:
            self.current_index -= 1
            self.question_start = time.time()
            self.show_interview()

    def next_question(self):
        self.store_current()
        if self.current_index < len(self.session_questions) - 1:
            self.current_index += 1
            self.question_start = time.time()
            self.show_interview()
        else:
            self.finish_interview()

    def skip_question(self):
        self.store_current()
        if messagebox.askyesno("Skip question", "Move on without answering this question?"):
            self.next_question()

    def toggle_pause(self):
        if not self.paused:
            self.store_current()
            self.paused = True
            self.stop_timer()
            messagebox.showinfo("Interview paused", "Your answer is saved for this session. Press Resume to continue.")
            # Replace Pause button with Resume in the footer.
            for widget in self.content.winfo_children():
                if isinstance(widget, tk.Frame):
                    for child in widget.winfo_children():
                        if isinstance(child, tk.Button) and child.cget("text") == "Pause":
                            child.configure(text="Resume")
            self.paused = True
        else:
            self.paused = False
            self.question_start = time.time()
            self.tick()
            for widget in self.content.winfo_children():
                if isinstance(widget, tk.Frame):
                    for child in widget.winfo_children():
                        if isinstance(child, tk.Button) and child.cget("text") == "Resume":
                            child.configure(text="Pause")

    # ---------- Evaluation and result ----------
    def evaluate_answer(self, answer, focus):
        words = answer.split()
        word_count = len(words)
        lower = answer.lower()
        score = 0
        feedback = []

        if word_count >= 35:
            score += 2
        elif word_count >= 15:
            score += 1
            feedback.append("Add a little more detail to fully explain your point.")
        else:
            feedback.append("Expand your answer with context and a specific example.")

        structure_terms = ["for example", "such as", "because", "therefore", "as a result",
                           "first", "then", "finally", "situation", "task", "action"]
        if any(term in lower for term in structure_terms):
            score += 2
        else:
            feedback.append("Use a clear structure and explain why or how.")

        personal_terms = ["i ", "my ", "we ", "our ", "i'm", "i am"]
        if any(term in lower for term in personal_terms):
            score += 1
        else:
            feedback.append("Make your own contribution clear using 'I' statements.")

        focus_words = [w.strip(".,:;()") for w in focus.lower().split() if len(w) > 4]
        matched = sum(1 for word in set(focus_words) if word in lower)
        if focus_words and matched >= max(1, len(set(focus_words)) // 4):
            score += 2
        else:
            feedback.append("Check the focus points and make sure your answer addresses the question.")

        if word_count > 180:
            feedback.append("Try to be more concise; keep the key points and remove repetition.")
        if not answer.strip():
            score = 0
            feedback = ["No answer was entered. Try again and attempt every question."]
        if not feedback:
            feedback.append("Good structure. Keep practicing with specific evidence and examples.")
        return min(score, 7), word_count, feedback

    def finish_interview(self):
        self.store_current()
        self.stop_timer()
        duration = max(0, int(time.time() - self.session_start))
        reviews = []
        for q, answer in zip(self.session_questions, self.session_answers):
            reviews.append(self.evaluate_answer(answer, q[1]))
        total = sum(r[0] for r in reviews)
        max_score = len(reviews) * 7
        percentage = round(total / max_score * 100) if max_score else 0
        result = {
            "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "name": self.name_var.get().strip() or "Candidate",
            "goal": self.goal_var.get(),
            "category": self.category_var.get(),
            "difficulty": self.difficulty_var.get(),
            "duration_seconds": duration,
            "score": total,
            "max_score": max_score,
            "percentage": percentage,
            "questions": [
                {"question": q[0], "focus": q[1], "framework": q[2],
                 "difficulty": q[3], "answer": a, "score": r[0],
                 "word_count": r[1], "feedback": r[2], "notes": n}
                for q, a, r, n in zip(self.session_questions, self.session_answers, reviews, self.session_notes)
            ]
        }
        self.history.append(result)
        save_json(HISTORY_FILE, self.history)
        self.last_result = result
        self.show_results(result)

    def show_results(self, result):
        self.clear_content()
        self.page_header("Your performance report", "Review your answers, strengths and improvement areas.", "")
        outer = tk.Frame(self.content, bg=self.BG, padx=28)
        outer.pack(fill="both", expand=True)
        summary = self.card(outer, 22, 17)
        summary.pack(fill="x")
        tk.Label(summary, text=f"Well done, {result['name']}!", bg=self.WHITE, fg=self.NAVY,
                 font=("Segoe UI", 17, "bold")).pack(anchor="w")
        row = tk.Frame(summary, bg=self.WHITE)
        row.pack(fill="x", pady=(8, 0))
        tk.Label(row, text=f"{result['percentage']}%", bg=self.WHITE, fg=self.BLUE,
                 font=("Segoe UI", 30, "bold")).pack(side="left")
        tk.Label(row, text=f"  {result['score']} / {result['max_score']} points\n  {result['category']}  •  {result['goal']}  •  {self.format_duration(result['duration_seconds'])}",
                 bg=self.WHITE, fg=self.MUTED, justify="left",
                 font=("Segoe UI", 9)).pack(side="left", padx=12)
        bar = ttk.Progressbar(summary, maximum=100, value=result["percentage"],
                              style="Horizontal.TProgressbar")
        bar.pack(fill="x", pady=(12, 0))
        if result["percentage"] >= 75:
            verdict = "Strong practice result — keep refining your examples."
        elif result["percentage"] >= 45:
            verdict = "Good start — review the suggestions and practice again."
        else:
            verdict = "Use this report as a guide. Try shorter, structured answers and repeat the session."
        self.label(summary, verdict, 9, self.GREEN if result["percentage"] >= 75 else self.ORANGE).pack(anchor="w", pady=(8, 0))

        body = tk.Frame(outer, bg=self.BG)
        body.pack(fill="both", expand=True, pady=(14, 0))
        tk.Label(body, text="ANSWER-BY-ANSWER REVIEW", bg=self.BG, fg=self.BLUE,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(0, 8))
        canvas = tk.Canvas(body, bg=self.BG, highlightthickness=0)
        scroll = ttk.Scrollbar(body, orient="vertical", command=canvas.yview)
        review = tk.Frame(canvas, bg=self.BG)
        review.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=review, anchor="nw", width=790)
        canvas.configure(yscrollcommand=scroll.set)
        canvas.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

        for idx, item in enumerate(result["questions"], 1):
            c = self.card(review, 15, 12)
            c.pack(fill="x", pady=(0, 8), padx=2)
            top = tk.Frame(c, bg=self.WHITE)
            top.pack(fill="x")
            tk.Label(top, text=f"{idx}. {item['question']}", bg=self.WHITE, fg=self.NAVY,
                     font=("Segoe UI", 10, "bold"), wraplength=650, justify="left").pack(side="left", fill="x", expand=True)
            tk.Label(top, text=f"{item['score']}/7", bg="#eef2ff", fg=self.BLUE,
                     font=("Segoe UI", 9, "bold"), padx=8, pady=4).pack(side="right")
            ans = item["answer"] or "No answer provided."
            tk.Label(c, text=f"Your answer: {ans[:500]}{'…' if len(ans) > 500 else ''}",
                     bg=self.WHITE, fg=self.MUTED, font=("Segoe UI", 9),
                     wraplength=750, justify="left").pack(anchor="w", pady=(7, 5))
            for tip in item["feedback"]:
                tk.Label(c, text="• " + tip, bg=self.WHITE, fg=self.ORANGE,
                         font=("Segoe UI", 8), wraplength=750, justify="left").pack(anchor="w", pady=1)
            actions = tk.Frame(c, bg=self.WHITE)
            actions.pack(fill="x", pady=(6, 0))
            self.button(actions, "Show answer framework", lambda it=item: self.show_framework(it),
                        primary=False).pack(side="left")
            self.button(actions, "Save question ☆", lambda it=item: self.add_bookmark(it),
                        primary=False).pack(side="left", padx=7)

        bottom = tk.Frame(self.content, bg=self.WHITE, padx=28, pady=10)
        bottom.pack(fill="x")
        self.button(bottom, "Export report CSV", lambda: self.export_result(result), primary=False).pack(side="left")
        self.button(bottom, "Practice again", self.show_setup).pack(side="right")

    def show_framework(self, item):
        messagebox.showinfo("Answer framework", f"Question:\n{item['question']}\n\nSuggested framework:\n{item['framework']}\n\nFocus points:\n{item['focus']}")

    @staticmethod
    def format_duration(seconds):
        return f"{seconds // 60:02d}:{seconds % 60:02d}"

    # ---------- Question bank ----------
    def show_bank(self):
        self.clear_content()
        self.page_header("Explore the question bank", "Browse questions, review answer frameworks and save useful questions.", "bank")
        outer = tk.Frame(self.content, bg=self.BG, padx=28)
        outer.pack(fill="both", expand=True)
        controls = self.card(outer, 16, 13)
        controls.pack(fill="x")
        category = tk.StringVar(value="All categories")
        search = tk.StringVar()
        top = tk.Frame(controls, bg=self.WHITE)
        top.pack(fill="x")
        ttk.Combobox(top, textvariable=category,
                     values=["All categories"] + list(QUESTION_BANK.keys()),
                     state="readonly", width=28).pack(side="left")
        entry = tk.Entry(top, textvariable=search, font=("Segoe UI", 9), relief="solid", bd=1)
        entry.pack(side="left", fill="x", expand=True, padx=10, ipady=6)
        tk.Label(top, text="Search question...", bg=self.WHITE, fg=self.MUTED,
                 font=("Segoe UI", 8)).pack(side="right")

        results = tk.Frame(outer, bg=self.BG)
        results.pack(fill="both", expand=True, pady=12)

        def refresh(*_):
            for child in results.winfo_children():
                child.destroy()
            query = search.get().lower().strip()
            cats = QUESTION_BANK.items() if category.get() == "All categories" else [(category.get(), QUESTION_BANK[category.get()])]
            matches = []
            for cat, questions in cats:
                for q in questions:
                    if query in q[0].lower() or query in q[1].lower():
                        matches.append((cat, q))
            if not matches:
                self.label(results, "No matching questions. Try another search.", 10, self.MUTED, bg=self.BG).pack(anchor="w")
                return
            canvas = tk.Canvas(results, bg=self.BG, highlightthickness=0)
            scroll = ttk.Scrollbar(results, orient="vertical", command=canvas.yview)
            inner = tk.Frame(canvas, bg=self.BG)
            inner.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
            canvas.create_window((0, 0), window=inner, anchor="nw", width=790)
            canvas.configure(yscrollcommand=scroll.set)
            canvas.pack(side="left", fill="both", expand=True)
            scroll.pack(side="right", fill="y")
            for cat, q in matches:
                c = self.card(inner, 15, 12)
                c.pack(fill="x", pady=(0, 8), padx=2)
                self.label(c, f"{cat}  •  {q[3]}", 8, self.BLUE, True).pack(anchor="w")
                self.label(c, q[0], 10, self.NAVY, True, wraplength=740, justify="left").pack(anchor="w", pady=(5, 4))
                self.label(c, "Focus: " + q[1], 8, self.MUTED, wraplength=740, justify="left").pack(anchor="w")
                row = tk.Frame(c, bg=self.WHITE)
                row.pack(fill="x", pady=(7, 0))
                self.button(row, "View framework", lambda item=q: self.show_framework({
                    "question": item[0], "focus": item[1], "framework": item[2]}), primary=False).pack(side="left")
                self.button(row, "Save ☆", lambda item=q, cat_name=cat: self.add_bookmark({
                    "question": item[0], "focus": item[1], "framework": item[2],
                    "difficulty": item[3], "category": cat_name}), primary=False).pack(side="left", padx=7)
            self.label(outer, f"{len(matches)} questions found", 8, self.MUTED).pack(anchor="w")

        category.trace_add("write", refresh)
        search.trace_add("write", refresh)
        refresh()

    # ---------- Saved questions ----------
    def add_bookmark(self, item):
        question = item.get("question", "")
        if any(saved.get("question") == question for saved in self.bookmarks):
            messagebox.showinfo("Already saved", "This question is already in your saved list.")
            return
        self.bookmarks.append({
            "question": question,
            "focus": item.get("focus", ""),
            "framework": item.get("framework", ""),
            "difficulty": item.get("difficulty", "Practice"),
            "category": item.get("category", self.category_var.get())
        })
        save_json(BOOKMARK_FILE, self.bookmarks)
        messagebox.showinfo("Saved", "Question added to Saved Questions.")

    def show_bookmarks(self):
        self.clear_content()
        self.page_header("Your saved questions", "Keep useful questions and frameworks together.", "bookmarks")
        outer = tk.Frame(self.content, bg=self.BG, padx=28)
        outer.pack(fill="both", expand=True)
        if not self.bookmarks:
            c = self.card(outer, 24, 24)
            c.pack(fill="x")
            self.label(c, "No saved questions yet", 13, self.NAVY, True).pack(anchor="w")
            self.label(c, "Save questions from the Question Bank or your interview report.", 9, self.MUTED).pack(anchor="w", pady=(5, 0))
            return
        canvas = tk.Canvas(outer, bg=self.BG, highlightthickness=0)
        scroll = ttk.Scrollbar(outer, orient="vertical", command=canvas.yview)
        inner = tk.Frame(canvas, bg=self.BG)
        inner.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=inner, anchor="nw", width=790)
        canvas.configure(yscrollcommand=scroll.set)
        canvas.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")
        for item in list(self.bookmarks):
            c = self.card(inner, 16, 13)
            c.pack(fill="x", pady=(0, 8), padx=2)
            self.label(c, f"{item.get('category', '')}  •  {item.get('difficulty', '')}", 8, self.BLUE, True).pack(anchor="w")
            self.label(c, item["question"], 10, self.NAVY, True, wraplength=730).pack(anchor="w", pady=(5, 4))
            self.label(c, "Focus: " + item.get("focus", ""), 8, self.MUTED, wraplength=730).pack(anchor="w")
            row = tk.Frame(c, bg=self.WHITE)
            row.pack(fill="x", pady=(7, 0))
            self.button(row, "View framework", lambda it=item: self.show_framework(it), primary=False).pack(side="left")
            self.button(row, "Remove", lambda it=item: self.remove_bookmark(it), primary=False,
                        color="#fff0f0", fg=self.RED).pack(side="left", padx=7)

    def remove_bookmark(self, item):
        self.bookmarks = [saved for saved in self.bookmarks if saved.get("question") != item.get("question")]
        save_json(BOOKMARK_FILE, self.bookmarks)
        self.show_bookmarks()

    # ---------- History / export ----------
    def show_history(self):
        self.clear_content()
        self.page_header("My progress", "Track your completed practice sessions over time.", "history")
        outer = tk.Frame(self.content, bg=self.BG, padx=28)
        outer.pack(fill="both", expand=True)
        if not self.history:
            c = self.card(outer, 24, 24)
            c.pack(fill="x")
            self.label(c, "Your practice history will appear here.", 12, self.NAVY, True).pack(anchor="w")
            self.label(c, "Complete your first mock interview to start tracking progress.", 9, self.MUTED).pack(anchor="w", pady=(5, 0))
            return
        avg = round(sum(x.get("percentage", 0) for x in self.history) / len(self.history))
        best = max(x.get("percentage", 0) for x in self.history)
        stats = self.card(outer, 16, 13)
        stats.pack(fill="x", pady=(0, 12))
        self.label(stats, f"Sessions: {len(self.history)}     Average: {avg}%     Best: {best}%",
                   11, self.NAVY, True).pack(anchor="w")
        table_card = self.card(outer, 12, 12)
        table_card.pack(fill="both", expand=True)
        cols = ("date", "category", "goal", "score", "duration")
        tree = ttk.Treeview(table_card, columns=cols, show="headings", height=12)
        headings = {"date": "Date", "category": "Category", "goal": "Goal",
                    "score": "Score", "duration": "Duration"}
        widths = {"date": 145, "category": 240, "goal": 100, "score": 100, "duration": 100}
        for col in cols:
            tree.heading(col, text=headings[col])
            tree.column(col, width=widths[col], anchor="w")
        tree.pack(fill="both", expand=True)
        for idx, item in reversed(list(enumerate(self.history))):
            tree.insert("", "end", iid=str(idx), values=(
                item.get("date", ""), item.get("category", ""), item.get("goal", ""),
                f"{item.get('percentage', 0)}%", self.format_duration(item.get("duration_seconds", 0))))
        def open_selected(_event=None):
            selected = tree.selection()
            if selected:
                self.show_results(self.history[int(selected[0])])
        tree.bind("<Double-1>", open_selected)
        self.label(table_card, "Double-click a session to open its report.", 8, self.MUTED).pack(anchor="w", pady=(8, 0))
        row = tk.Frame(outer, bg=self.BG)
        row.pack(fill="x", pady=10)
        self.button(row, "Export all history (CSV)", self.export_history, primary=False).pack(side="left")
        self.button(row, "Clear history", self.clear_history, primary=False,
                    color="#fff0f0", fg=self.RED).pack(side="right")

    def clear_history(self):
        if messagebox.askyesno("Clear history", "Delete all saved interview sessions from this computer?"):
            self.history = []
            save_json(HISTORY_FILE, self.history)
            self.show_history()

    def export_result(self, result):
        path = filedialog.asksaveasfilename(defaultextension=".csv",
                    filetypes=[("CSV files", "*.csv")], initialfile="mock_interview_report.csv")
        if not path:
            return
        try:
            with open(path, "w", newline="", encoding="utf-8-sig") as file:
                writer = csv.writer(file)
                writer.writerow(["Question", "Answer", "Score", "Word Count", "Feedback"])
                for item in result["questions"]:
                    writer.writerow([item["question"], item["answer"], item["score"],
                                     item["word_count"], " | ".join(item["feedback"])])
            messagebox.showinfo("Export complete", f"Report saved to:\n{path}")
        except OSError as exc:
            messagebox.showerror("Export error", str(exc))

    def export_history(self):
        path = filedialog.asksaveasfilename(defaultextension=".csv",
                    filetypes=[("CSV files", "*.csv")], initialfile="interview_history.csv")
        if not path:
            return
        try:
            with open(path, "w", newline="", encoding="utf-8-sig") as file:
                writer = csv.writer(file)
                writer.writerow(["Date", "Name", "Goal", "Category", "Difficulty", "Score", "Percentage", "Duration"])
                for item in self.history:
                    writer.writerow([item.get("date"), item.get("name"), item.get("goal"),
                                     item.get("category"), item.get("difficulty"),
                                     f"{item.get('score')}/{item.get('max_score')}",
                                     item.get("percentage"), item.get("duration_seconds")])
            messagebox.showinfo("Export complete", f"History saved to:\n{path}")
        except OSError as exc:
            messagebox.showerror("Export error", str(exc))


if __name__ == "__main__":
    root = tk.Tk()
    app = MockInterviewerPro(root)
    root.mainloop()
