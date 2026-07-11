import customtkinter as ctk
from theme import *
from database import save_profile, get_profile, save_interview, get_history
from tkinter import filedialog
from ai.resume_ai import read_pdf, read_docx
from ai.gemini_ai import analyze_resume,generate_question,evaluate_answer,generate_hr_question,evaluate_hr_answer
from ai.technical_ai import generate_question, evaluate_answer
from ai.company_ai import generate_company_question
import re
from database import save_interview
from ai.hr_ai import generate_hr_question, evaluate_hr_answer
from database import connect
import matplotlib.pyplot as plt
from ai.voice_ai import listen
from ai.aptitude_ai import generate_aptitude_question
from database import (
    total_interviews,
    average_score,
    company_statistics
)
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


# ==========================================
# Appearance
# ==========================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class InterviewAce:

    def __init__(self):

        # ---------------- Window ----------------

        self.app = ctk.CTk()
        self.aptitude_score = 0
        self.aptitude_score += 1

        self.app.title("InterviewAce AI")

        self.app.geometry("1400x800")

        self.app.configure(fg_color=BACKGROUND)

        self.app.resizable(False, False)

        # ---------------- Build UI ----------------

        self.create_layout()

        self.show_dashboard()

    # ==========================================
    # Layout
    # ==========================================

    def create_layout(self):

        # Sidebar

        self.sidebar = ctk.CTkFrame(
            self.app,
            width=260,
            fg_color=SIDEBAR,
            corner_radius=0
        )

        self.sidebar.pack(
            side="left",
            fill="y"
        )

        self.sidebar.pack_propagate(False)

        # Main Area

        self.main_frame = ctk.CTkFrame(
            self.app,
            fg_color=BACKGROUND
        )

        self.main_frame.pack(
            side="right",
            expand=True,
            fill="both"
        )

        # Header

        self.header = ctk.CTkFrame(
            self.main_frame,
            height=80,
            fg_color=CARD,
            corner_radius=0
        )

        self.header.pack(
            fill="x"
        )

        self.header.pack_propagate(False)

        # Content

        self.content = ctk.CTkFrame(
            self.main_frame,
            fg_color=BACKGROUND
        )

        self.content.pack(
            expand=True,
            fill="both",
            padx=20,
            pady=20
        )

        # Footer

        self.footer = ctk.CTkFrame(
            self.main_frame,
            height=35,
            fg_color=CARD
        )

        self.footer.pack(
            fill="x",
            side="bottom"
        )

        self.footer.pack_propagate(False)

        self.build_sidebar()

        self.build_header()

        self.build_footer()

    # ==========================================
    # Sidebar
    # ==========================================

    def build_sidebar(self):

        ctk.CTkLabel(
            self.sidebar,
            text="🎯",
            font=("Segoe UI",42)
        ).pack(
            pady=(25,10)
        )

        ctk.CTkLabel(
            self.sidebar,
            text="InterviewAce AI",
            font=HEADER_FONT,
            text_color=TEXT
        ).pack()

        ctk.CTkLabel(
            self.sidebar,
            text="AI Interview Coach",
            font=SUBTITLE_FONT,
            text_color=TEXT_SECONDARY
        ).pack(
            pady=(0,30)
        )

        menu = [

            ("🏠 Dashboard", self.show_dashboard),

            ("👤 Profile",
             lambda:self.show_page("Profile")),

            ("💻 Technical",
             lambda:self.show_page("Technical")),

            ("🧠 HR Interview",
             lambda:self.show_page("HR")),

            ("📝 Aptitude",
             lambda:self.show_page("Aptitude")),

            ("🤖 AI Feedback",
             lambda:self.show_page("Feedback")),

            ("📊 Analytics",
             lambda:self.show_page("Analytics")),

            ("⚙ Settings",
             lambda:self.show_page("Settings"))

        ]

        for text, command in menu:

            ctk.CTkButton(

                self.sidebar,

                text=text,

                width=220,

                height=45,

                fg_color="transparent",

                hover_color=PRIMARY,

                text_color=TEXT,

                corner_radius=12,

                font=BUTTON_FONT,

                anchor="w",

                command=command

            ).pack(
                pady=6
            )

        ctk.CTkButton(

            self.sidebar,

            text="🚪 Exit",

            width=220,

            height=45,

            fg_color=ERROR,

            hover_color="#B91C1C",

            text_color="white",

            command=self.app.destroy

        ).pack(
            side="bottom",
            pady=25
        )

    # ==========================================
    # Header
    # ==========================================

    def build_header(self):

        left = ctk.CTkFrame(
            self.header,
            fg_color="transparent"
        )

        left.pack(
            side="left",
            padx=20,
            pady=15
        )

        ctk.CTkLabel(
            left,
            text="InterviewAce AI",
            font=TITLE_FONT,
            text_color=TEXT
        ).pack(
            anchor="w"
        )

        ctk.CTkLabel(
            left,
            text="Your Personal AI Interview Coach",
            font=SUBTITLE_FONT,
            text_color=TEXT_SECONDARY
        ).pack(
            anchor="w"
        )

        right = ctk.CTkFrame(
            self.header,
            fg_color="transparent"
        )

        right.pack(
            side="right",
            padx=20
        )

        ctk.CTkButton(
            right,
            text="🔔",
            width=45,
            height=45,
            fg_color=PRIMARY
        ).pack(
            side="left",
            padx=10
        )

        ctk.CTkLabel(
            right,
            text="👤 Sathwika",
            font=("Segoe UI",16,"bold"),
            text_color=TEXT
        ).pack(
            side="left"
        )

    # ==========================================
    # Footer
    # ==========================================

    def build_footer(self):

        ctk.CTkLabel(
            self.footer,
            text="© 2026 InterviewAce AI | Developed by Sathwika",
            font=FOOTER_FONT,
            text_color=TEXT_SECONDARY
        ).pack(
            pady=8
        )
            # ==========================================
    # Utility
    # ==========================================

    def clear_content(self):

        for widget in self.content.winfo_children():
            widget.destroy()

    # ==========================================
    # Dashboard
    # ==========================================

    def show_dashboard(self):

        self.clear_content()

        # Title

        ctk.CTkLabel(
            self.content,
            text="Welcome Back 👋",
            font=("Segoe UI", 34, "bold"),
            text_color=TEXT
        ).pack(
            anchor="w",
            pady=(10, 5)
        )

        ctk.CTkLabel(
            self.content,
            text="Ready to crack your dream company today?",
            font=("Segoe UI", 18),
            text_color=TEXT_SECONDARY
        ).pack(
            anchor="w",
            pady=(0, 25)
        )


        # ======================================
        # Cards
        # ======================================

        cards = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )

        cards.pack(
            fill="x",
            pady=10
        )

        self.create_card(
            cards,
            "🎯 Interviews",
            "24"
        )

        self.create_card(
            cards,
            "📈 Average Score",
            "89%"
        )

        self.create_card(
            cards,
            "🔥 Daily Goal",
            "2 / 5"
        )

        self.create_card(
            cards,
            "🏆 Rank",
            "#14"
        )

        # ======================================
        # AI Tip
        # ======================================

        tip = ctk.CTkFrame(
            self.content,
            fg_color=CARD,
            corner_radius=15
        )

        tip.pack(
            fill="x",
            pady=25
        )

        ctk.CTkLabel(
            tip,
            text="💡 AI Tip of the Day",
            font=HEADER_FONT,
            text_color=TEXT
        ).pack(
            anchor="w",
            padx=20,
            pady=(15, 5)
        )

        ctk.CTkLabel(
            tip,
            text="Practice every answer using the STAR Method. Recruiters prefer structured answers.",
            wraplength=900,
            justify="left",
            font=SUBTITLE_FONT,
            text_color=TEXT_SECONDARY
        ).pack(
            anchor="w",
            padx=20,
            pady=(0, 15)
        )
        

        # ======================================
        # Recent Activity
        # ======================================

        activity = ctk.CTkFrame(
            self.content,
            fg_color=CARD,
            corner_radius=15
        )

        activity.pack(
            fill="both",
            expand=True
        )

        ctk.CTkLabel(
            activity,
            text="📌 Recent Activity",
            font=HEADER_FONT,
            text_color=TEXT
        ).pack(
            anchor="w",
            padx=20,
            pady=(15, 20)
        )

        logs = [

            "✔ Amazon Technical Interview Completed",

            "✔ Solved 25 Aptitude Questions",

            "✔ Resume Score Increased to 91%",

            "✔ HR Mock Interview Completed",

            "✔ Daily Goal Achieved"

        ]

        for item in logs:

            ctk.CTkLabel(
                activity,
                text=item,
                font=SUBTITLE_FONT,
                text_color=TEXT_SECONDARY
            ).pack(
                anchor="w",
                padx=35,
                pady=4
            )

    # ==========================================
    # Dashboard Card
    # ==========================================

    def create_card(self, parent, title, value):

        card = ctk.CTkFrame(
            parent,
            width=220,
            height=130,
            fg_color=CARD,
            corner_radius=18
        )

        card.pack(
            side="left",
            padx=12
        )

        card.pack_propagate(False)

        ctk.CTkLabel(
            card,
            text=title,
            font=CARD_TITLE,
            text_color=TEXT_SECONDARY
        ).pack(
            pady=(20, 8)
        )

        ctk.CTkLabel(
            card,
            text=value,
            font=CARD_VALUE,
            text_color=TEXT
        ).pack()
            # ==========================================
    # Navigation
    # ==========================================

    def show_page(self, page):

        if page == "Dashboard":
            self.show_dashboard()

        elif page == "Profile":
            self.profile_page()

        elif page == "Technical":
            self.technical_page()

        elif page == "HR":
            self.hr_page()

        elif page == "Aptitude":
            self.aptitude_page()

        elif page == "Feedback":
            self.feedback_page()

        elif page == "Analytics":
            self.analytics_page()

        elif page == "Settings":
            self.settings_page()

    # ==========================================
    # Profile Page
    # ==========================================

    def profile_page(self):

        self.clear_content()

        ctk.CTkLabel(
            self.content,
            text="👤 Candidate Profile",
            font=("Segoe UI",30,"bold"),
            text_color=TEXT
        ).pack(anchor="w", pady=(5,20))

        form = ctk.CTkFrame(
            self.content,
            fg_color=CARD,
            corner_radius=15
        )

        form.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        self.name_entry = ctk.CTkEntry(
            form,
            width=500,
            placeholder_text="Full Name"
        )
        self.name_entry.pack(pady=10)

        self.email_entry = ctk.CTkEntry(
            form,
            width=500,
            placeholder_text="Email"
        )
        self.email_entry.pack(pady=10)

        self.phone_entry = ctk.CTkEntry(
            form,
            width=500,
            placeholder_text="Phone Number"
        )
        self.phone_entry.pack(pady=10)

        self.college_entry = ctk.CTkEntry(
            form,
            width=500,
            placeholder_text="College"
        )
        self.college_entry.pack(pady=10)

        self.branch_entry = ctk.CTkEntry(
            form,
            width=500,
            placeholder_text="Branch"
        )
        self.branch_entry.pack(pady=10)

        self.cgpa_entry = ctk.CTkEntry(
            form,
            width=500,
            placeholder_text="CGPA"
        )
        self.cgpa_entry.pack(pady=10)

        self.skills_box = ctk.CTkTextbox(
            form,
            width=500,
            height=120
        )

        self.skills_box.pack(pady=10)

        self.skills_box.insert(
            "0.0",
            "Python, SQL, Java..."
        )

        ctk.CTkButton(
            form,
            text="💾 Save Profile",
            width=220,
            height=45,
            fg_color=PRIMARY,
            command=self.save_profile
        ).pack(pady=20)

        profile = get_profile()
        if profile:

          self.name_entry.insert(0, profile[0])
          self.email_entry.insert(0, profile[1])
          self.phone_entry.insert(0, profile[2])
          self.college_entry.insert(0, profile[3])
          self.branch_entry.insert(0, profile[4])
          self.cgpa_entry.insert(0, profile[5])

          self.skills_box.delete("1.0", "end")
          self.skills_box.insert("1.0", profile[6])
          print(profile)
        ctk.CTkButton(
          form,
          text="📄 Upload Resume",
           width=220,
           height=45,
           fg_color=PRIMARY,
           command=self.upload_resume
           ).pack(pady=10)

    # ==========================================
    # Save Profile
    # ==========================================

    def save_profile(self):

        name = self.name_entry.get()

        email = self.email_entry.get()

        phone = self.phone_entry.get()

        college = self.college_entry.get()

        branch = self.branch_entry.get()

        cgpa = self.cgpa_entry.get()

        skills = self.skills_box.get(
            "0.0",
            "end"
        ).strip()

        save_profile(

        name,

        email,

        phone,

        college,

        branch,

        cgpa,

        skills

    )
            # ==========================================
    # Technical Interview Page
    # ==========================================

    def technical_page(self):

     self.clear_content()

     ctk.CTkLabel(
        self.content,
        text="💻 Technical Interview",
        font=("Segoe UI", 30, "bold"),
        text_color=TEXT
    ).pack(anchor="w", pady=20)

     companies = [
        "Amazon",
        "Google",
        "Microsoft",
        "TCS",
        "Infosys",
        "Wipro",
        "Accenture"
    ]

     self.company_box = ctk.CTkComboBox(
        self.content,
        values=companies,
        width=300
    )
     self.company_box.pack(pady=10)
     self.company_box.set("Amazon")

     languages = [
        "Python",
        "Java",
        "C",
        "C++",
        "JavaScript",
        "SQL"
    ]

     self.language_box = ctk.CTkComboBox(
        self.content,
        values=languages,
        width=300
    )
     self.language_box.pack(pady=10)
     self.language_box.set("Python")

     ctk.CTkButton(
        self.content,
        text="🚀 Start Technical Interview",
        command=self.start_technical_interview
    ).pack(pady=20)
    # ==========================================
    # HR Interview Page
    # ==========================================

    def hr_page(self):

        self.clear_content()

        ctk.CTkLabel(

            self.content,

            text="🧠 HR Interview",

            font=("Segoe UI",30,"bold"),

            text_color=TEXT

        ).pack(anchor="w")

        ctk.CTkLabel(

            self.content,

            text="Practice HR Questions with AI",

            font=SUBTITLE_FONT,

            text_color=TEXT_SECONDARY

        ).pack(anchor="w", pady=(0,20))

        self.hr_question = ctk.CTkTextbox(

            self.content,

            width=900,

            height=350

        )

        self.hr_question.pack()

        self.hr_question.insert(

            "0.0",

            "Tell me about yourself."

        )

        ctk.CTkButton(

            self.content,

            text="🎤 Start HR Interview",

            width=220,

            height=45,

            fg_color=PRIMARY,

            command=self.start_hr_interview

        ).pack(pady=25)

    # ==========================================
    # Aptitude Page
    # ==========================================

    def aptitude_page(self):

     self.clear_content()

     ctk.CTkLabel(
        self.content,
        text="📝 Aptitude Test",
        font=("Segoe UI", 30, "bold"),
        text_color=TEXT
    ).pack(anchor="w", pady=20)

     ctk.CTkLabel(
        self.content,
        text="Choose Aptitude Category",
        font=("Segoe UI", 18)
    ).pack(anchor="w")

     categories = [
        "Quantitative",
        "Logical",
        "Verbal",
        "Reasoning",
        "Data Interpretation",
        "Puzzle"
    ]

     self.category_box = ctk.CTkComboBox(
        self.content,
        values=categories,
        width=300
    )

     self.category_box.set("Quantitative")

     self.category_box.pack(pady=15)

     ctk.CTkButton(
        self.content,
        text="🚀 Start Aptitude Test",
        width=250,
        height=45,
        fg_color=PRIMARY,
        command=self.start_aptitude_test
    ).pack(pady=25)
    def start_aptitude_test(self):

     category = self.category_box.get()

     self.question_data = generate_aptitude_question(category)

     self.clear_content()

     ctk.CTkLabel(
        self.content,
        text=f"{category} Aptitude Test",
        font=("Segoe UI", 28, "bold"),
        text_color=TEXT
    ).pack(anchor="w", pady=20)

    # Show Question
     ctk.CTkLabel(
        self.content,
        text=self.question_data["question"],
        font=("Segoe UI", 20),
        wraplength=900,
        justify="left"
    ).pack(anchor="w", pady=20)

    # Selected answer
     self.answer_var = ctk.StringVar(value="")

    # Show Options
     for option in self.question_data["options"]:

        ctk.CTkRadioButton(
            self.content,
            text=option,
            variable=self.answer_var,
            value=option
        ).pack(anchor="w", pady=5)

    # Submit Button
     ctk.CTkButton(
        self.content,
        text="Submit Answer",
        width=220,
        height=45,
        fg_color=PRIMARY,
        command=self.check_aptitude_answer
    ).pack(pady=30)
    def countdown(self):

     if self.time_left > 0:

        self.timer_label.configure(
            text=f"Time Left : {self.time_left} sec"
        )

        self.time_left -= 1

        self.app.after(1000, self.countdown)

     else:

        self.start_aptitude_test()
        self.countdown()
    def check_aptitude_answer(self):

     selected = self.answer_var.get()

     correct = self.question_data["answer"]

     explanation = self.question_data["explanation"]

     self.clear_content()

     if selected == correct:
        result = "✅ Correct!"
     else:
        result = f"❌ Wrong!\n\nCorrect Answer: {correct}"

     ctk.CTkLabel(
        self.content,
        text=result,
        font=("Segoe UI", 28, "bold")
    ).pack(pady=20)

     ctk.CTkLabel(
        self.content,
        text=explanation,
        wraplength=900
    ).pack(pady=20)

     ctk.CTkButton(
        self.content,
        text="Next Question",
        command=self.aptitude_page
    ).pack(pady=20)

    # ==========================================
    # Placeholder Functions
    # ==========================================

    def start_technical_interview(self):

     try:
        company = self.company_box.get()
        language = self.language_box.get()

        print(company)
        print(language)

        self.current_question = generate_company_question(
            company,
            language
        )

        print(self.current_question)

        self.clear_content()

        ctk.CTkLabel(
            self.content,
            text="Technical Interview",
            font=("Segoe UI", 30, "bold")
        ).pack(pady=20)

        question_box = ctk.CTkTextbox(
            self.content,
            width=1000,
            height=150
        )
        question_box.pack(pady=20)

        question_box.insert("1.0", self.current_question)
        question_box.configure(state="disabled")

        self.answer_box = ctk.CTkTextbox(
            self.content,
            width=1000,
            height=250
        )
        self.answer_box.pack(pady=20)
        ctk.CTkButton(
        self.content,
        text="🎤 Speak Answer",
        width=220,
        height=45,
       fg_color=PRIMARY,
       command=self.voice_answer
).pack(pady=10)

        ctk.CTkButton(
            self.content,
            text="Submit",
            command=self.evaluate_technical_answer
        ).pack()

     except Exception as e:
        print("ERROR:", e)
    def start_hr_interview(self):

     self.clear_content()

     self.current_hr_question = generate_hr_question()

     ctk.CTkLabel(
        self.content,
        text="🧠 AI HR Interview",
        font=("Segoe UI", 30, "bold"),
        text_color=TEXT
    ).pack(anchor="w", pady=20)

     question = ctk.CTkTextbox(
        self.content,
        width=1000,
        height=150
    )

     question.pack(pady=15)

     question.insert("1.0", self.current_hr_question)

     question.configure(state="disabled")

     self.hr_answer = ctk.CTkTextbox(
        self.content,
        width=1000,
        height=250
    )

     self.hr_answer.pack(pady=20)

     ctk.CTkButton(
        self.content,
        text="Submit Answer",
        width=220,
        height=45,
        fg_color=PRIMARY,
        command=self.evaluate_hr
    ).pack(pady=20)
    def evaluate_hr(self):

     answer = self.hr_answer.get("1.0","end").strip()

     report = evaluate_hr_answer(
        self.current_hr_question,
        answer
    )

     import re

     match = re.search(r"(\d+)/10", report)

     if match:
        score = match.group(1)
     else:
        score = "0"

     save_interview(
        "HR",
        score
    )

     self.show_resume_analysis(report)
    def voice_answer(self):

     answer = listen()

     self.answer_box.delete("1.0", "end")
     self.answer_box.insert("1.0", answer)
    def evaluate_technical_answer(self):

     answer = self.answer_box.get("1.0", "end").strip()

     if answer == "":
        return

     report = evaluate_answer(
        self.current_question,
        answer
    )
     from utils.report import create_report

     create_report(report)
     match = re.search(r"(\d+)/10", report)

     if match:
      score = match.group(1)
     else:
       score = "0"

     save_interview(
    "Technical",
    score
)

     self.clear_content()

     ctk.CTkLabel(
        self.content,
        text="AI Technical Feedback",
        font=("Segoe UI",30,"bold"),
        text_color=TEXT
    ).pack(anchor="w", pady=20)

     textbox = ctk.CTkTextbox(
        self.content,
        width=1000,
        height=520
    )

     textbox.pack(
        padx=20,
        pady=20,
        fill="both",
        expand=True
    )

     textbox.insert("1.0", report)

     textbox.configure(state="disabled")
    def evaluate_hr(self):

     answer = self.hr_answer.get("1.0", "end").strip()

     report = evaluate_hr_answer(
        self.current_hr_question,
        answer
    )

     self.clear_content()

     ctk.CTkLabel(
        self.content,
        text="🤖 AI HR Feedback",
        font=("Segoe UI", 30, "bold"),
        text_color=TEXT
    ).pack(anchor="w", pady=20)

     textbox = ctk.CTkTextbox(
        self.content,
        width=1000,
        height=520
    )

     textbox.pack(
        padx=20,
        pady=20,
        fill="both",
        expand=True
    )

     textbox.insert("1.0", report)

     textbox.configure(state="disabled")
            # ==========================================
    # AI Feedback Page
    # ==========================================

    def feedback_page(self):

        self.clear_content()

        ctk.CTkLabel(
            self.content,
            text="🤖 AI Feedback",
            font=("Segoe UI",30,"bold"),
            text_color=TEXT
        ).pack(anchor="w")

        feedback_frame = ctk.CTkFrame(
            self.content,
            fg_color=CARD,
            corner_radius=15
        )

        feedback_frame.pack(
            fill="both",
            expand=True,
            pady=20
        )

        feedback = """

Overall Score : 89%

✔ Excellent Communication

✔ Good Technical Knowledge

✔ Strong Problem Solving

✔ Good Confidence

⚠ Improve Eye Contact

⚠ Improve Body Language

Recommendation:

Practice Mock Interviews Daily.

"""

        textbox = ctk.CTkTextbox(
            feedback_frame,
            width=900,
            height=450
        )

        textbox.pack(
            padx=20,
            pady=20
        )

        textbox.insert(
            "0.0",
            feedback
        )

        textbox.configure(state="disabled")

    # ==========================================
    # Analytics Page
    # ==========================================
    def analytics_page(self):

     self.clear_content()

     ctk.CTkLabel(
        self.content,
        text="📊 Analytics Dashboard",
        font=("Segoe UI", 30, "bold"),
        text_color=TEXT
    ).pack(anchor="w", pady=(10, 20))

     total = total_interviews()
     avg = average_score()
     stats = company_statistics()

    # ==========================
    # Summary Cards
    # ==========================

     cards = ctk.CTkFrame(
        self.content,
        fg_color="transparent"
    )

     cards.pack(fill="x", pady=10)

     self.create_card(cards, "🎯 Interviews", str(total))
     self.create_card(cards, "⭐ Avg Score", f"{avg}/10")
     self.create_card(cards, "🏢 Companies", str(len(stats)))

    # ==========================
    # Graph
    # ==========================

     graph_frame = ctk.CTkFrame(
        self.content,
        fg_color=CARD,
        corner_radius=15
    )

     graph_frame.pack(
        fill="both",
        expand=True,
        pady=20
    )

     ctk.CTkLabel(
        graph_frame,
        text="Company Wise Interviews",
        font=("Segoe UI", 22, "bold"),
        text_color=TEXT
    ).pack(pady=15)

     if len(stats) == 0:

        ctk.CTkLabel(
            graph_frame,
            text="No Interview Data Available",
            font=("Segoe UI", 18)
        ).pack(pady=50)

        return

     companies = [x[0] for x in stats]
     counts = [x[1] for x in stats]

     fig = plt.Figure(figsize=(8,4), dpi=100)

     ax = fig.add_subplot(111)

     ax.bar(companies, counts)

     ax.set_title("Interview Count")

     ax.set_xlabel("Companies")

     ax.set_ylabel("Attempts")

     chart = FigureCanvasTkAgg(
        fig,
        master=graph_frame
    )

     chart.draw()

     chart.get_tk_widget().pack(fill="both", expand=True, padx=20, pady=10)
    
    # ==========================================
    # Settings
    # ==========================================

    def settings_page(self):

        self.clear_content()

        ctk.CTkLabel(
            self.content,
            text="⚙ Settings",
            font=("Segoe UI",30,"bold"),
            text_color=TEXT
        ).pack(anchor="w")

        settings = ctk.CTkFrame(
            self.content,
            fg_color=CARD,
            corner_radius=15
        )

        settings.pack(
            fill="both",
            expand=True,
            pady=20
        )

        ctk.CTkLabel(
            settings,
            text="Appearance Mode",
            font=("Segoe UI",18)
        ).pack(
            anchor="w",
            padx=20,
            pady=(20,5)
        )

        mode = ctk.CTkOptionMenu(
            settings,
            values=[
                "Dark",
                "Light",
                "System"
            ],
            command=self.change_theme
        )

        mode.pack(
            anchor="w",
            padx=20
        )

        ctk.CTkSwitch(
            settings,
            text="Enable Notifications"
        ).pack(
            anchor="w",
            padx=20,
            pady=20
        )

        ctk.CTkButton(
            settings,
            text="📥 Export Report",
            width=220,
            height=45,
            fg_color=PRIMARY
        ).pack(
            pady=20
        )

    # ==========================================
    # Theme
    # ==========================================

    def change_theme(self, mode):

        if mode == "Dark":

            ctk.set_appearance_mode("dark")

        elif mode == "Light":

            ctk.set_appearance_mode("light")

        else:

            ctk.set_appearance_mode("system")
    def upload_resume(self):

        file = filedialog.askopenfilename(
        filetypes=[
            ("PDF Files","*.pdf"),
            ("Word Files","*.docx")
        ]
    )

        if not file:
         return

        if file.endswith(".pdf"):
         text = read_pdf(file)
        else:
         text = read_docx(file)

        report = analyze_resume(text)

        self.show_resume_analysis(report)
    def get_history():

     conn = connect()
     cursor = conn.cursor()

     cursor.execute("""
        SELECT interview_type, score, date
        FROM interview_history
        ORDER BY id DESC
    """)

     data = cursor.fetchall()

     conn.close()

     return data
    def show_resume_analysis(self, report):

     self.clear_content()

     ctk.CTkLabel(
        self.content,
        text="📄 AI Resume Analysis",
        font=("Segoe UI",30,"bold"),
        text_color=TEXT
    ).pack(anchor="w", pady=20)

     frame = ctk.CTkFrame(
        self.content,
        fg_color=CARD,
        corner_radius=15
    )

     frame.pack(fill="both", expand=True)

     textbox = ctk.CTkTextbox(
        frame,
        width=950,
        height=500
    )

     textbox.pack(
         padx=20,
        pady=20,
        fill="both",
        expand=True
    )

     textbox.insert("1.0", report)

     textbox.configure(state="disabled")
    # ==========================================
    # Run
    # ==========================================

    def run(self):

        self.app.mainloop()


# ==========================================
# Main
# ==========================================

if __name__ == "__main__":

    app = InterviewAce()

    app.run()