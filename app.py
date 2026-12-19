"""Tkinter interface for the BBAT104 TQM Library Management System."""


class _LibraryPanelViews:
    def render_admin_dashboard_view(self):
        self.clear_content()
        metrics = get_dashboard_metrics(self.current_user["username"])
        bg = MAIN_BG
        card_bg = SURFACE_BG
        fg = PRIMARY_TEXT

        self.content_area.grid_columnconfigure(0, weight=1)
        self.content_area.grid_rowconfigure(3, weight=1)

        tk.Label(self.content_area, text="Administrator Dashboard",
                 font=("Helvetica", 15, "bold"), bg=bg, fg=fg).grid(row=0, column=0, sticky="w", pady=(0, 12))

        cards = tk.Frame(self.content_area, bg=bg)
        cards.grid(row=1, column=0, sticky="ew", pady=(0, 12))
        for index in range(5):
            cards.grid_columnconfigure(index, weight=1, uniform="summary")
        summary = (
            ("Titles", metrics["total_titles"]),
            ("Copies Available", metrics["available_copies"]),
            ("Active Loans", metrics["active_loans"]),
            ("Overdue Loans", metrics["overdue_loans"]),
            ("Pending Fines", f"₹{metrics['outstanding_fines']:.2f}"),
        )
        for index, (label, value) in enumerate(summary):
            tile = tk.Frame(cards, bg=card_bg, padx=10, pady=10, relief="flat", bd=1)
            tile.grid(row=0, column=index, sticky="nsew", padx=(0 if index == 0 else 6, 0))
            tk.Label(tile, text=label, bg=card_bg, fg=SECONDARY_TEXT,
                     font=("Helvetica", 9)).pack(anchor="center")
            tk.Label(tile, text=str(value), bg=card_bg, fg=fg,
                     font=("Helvetica", 13, "bold")).pack(pady=(4, 0), anchor="center")

        tk.Label(self.content_area, text="Inventory by Category",
                 font=("Helvetica", 11, "bold"), bg=bg, fg=fg).grid(row=2, column=0, sticky="w", pady=(0, 4))
        distribution = ttk.Treeview(self.content_area,
                                    columns=("category", "titles", "copies", "available", "borrowed"),
                                    show="headings", height=min(7, max(4, len(metrics["category_distribution"]))))
        for key, label in (("category", "Category"), ("titles", "Titles"), ("copies", "Copies"),
                           ("available", "Available"), ("borrowed", "Borrowed")):
            distribution.heading(key, text=label, anchor="w")
            distribution.column(key, width=150, minwidth=90, anchor="w", stretch=True)
        distribution.grid(row=3, column=0, sticky="nsew", pady=(0, 10))
        for row in metrics["category_distribution"]:
            distribution.insert("", "end", values=(row["category"], row["titles"], row["copies"],
                                                    row["available_copies"], row["borrowed_copies"]))

        tk.Label(self.content_area, text="Recent Activity",
                 font=("Helvetica", 11, "bold"), bg=bg, fg=fg).grid(row=4, column=0, sticky="w", pady=(0, 4))
        activity_frame = tk.Frame(self.content_area, bg=bg)
        activity_frame.grid(row=5, column=0, sticky="nsew")
        activity_frame.grid_rowconfigure(0, weight=1)
        activity_frame.grid_columnconfigure(0, weight=1)
        activity = ttk.Treeview(activity_frame, columns=("time", "user", "action", "details"),
                                show="headings", height=min(6, max(3, len(metrics["recent_activity"]))))
        for key, label, width in (("time", "Time", 150), ("user", "User", 110),
                                  ("action", "Action", 180), ("details", "Details", 420)):
            activity.heading(key, text=label, anchor="w")
            activity.column(key, width=width, minwidth=90, anchor="w", stretch=True)
        activity.grid(row=0, column=0, sticky="nsew")
        scrollbar = ttk.Scrollbar(activity_frame, orient="vertical", command=activity.yview)
        activity.configure(yscrollcommand=scrollbar.set)
        scrollbar.grid(row=0, column=1, sticky="ns")
        self.content_area.grid_rowconfigure(5, weight=1)
        for row in metrics["recent_activity"]:
            activity.insert("", "end", values=(row["timestamp"], row["username"], row["action"], row["details"]))

    def render_admin_students_view(self):
        self.clear_content()
        username = self.current_user["username"]
        bg = MAIN_BG
        fg = PRIMARY_TEXT
        tk.Label(
            self.content_area, text="Students, Borrowing & Fine Records",
            font=("Helvetica", 14, "bold"), bg=bg, fg=fg
        ).pack(anchor="w", pady=(0, 8))

        split = ttk.Panedwindow(self.content_area, orient="horizontal")
        split.pack(fill="both", expand=True)
        roster_frame = tk.Frame(split, bg=bg)
        detail_frame = tk.Frame(split, bg=bg)
        split.add(roster_frame, weight=1)
        split.add(detail_frame, weight=3)

        roster = ttk.Treeview(
            roster_frame, columns=("id", "roll", "name", "username", "active", "pending"),
            show="headings", selectmode="browse"
        )
        for key, label in (("id", "ID"), ("roll", "Roll No."), ("name", "Student"), ("username", "Username"),
                           ("active", "Loans"), ("pending", "Pending ₹")):
            roster.heading(key, text=label)
        roster.column("id", width=42, anchor="center")
        roster.column("name", width=145)
        roster.column("username", width=100)
        roster.column("pending", width=90, anchor="e")
        roster.pack(fill="both", expand=True)

        profile_label = tk.Label(
            detail_frame, text="Select a student to view their profile and records.",
            bg=bg, fg=fg, justify="left", anchor="w", wraplength=680
        )
        profile_label.pack(fill="x", pady=(0, 8))
        tabs = ttk.Notebook(detail_frame)
        tabs.pack(fill="both", expand=True)
        loans_tab = tk.Frame(tabs, bg=bg)
        payments_tab = tk.Frame(tabs, bg=bg)
        tabs.add(loans_tab, text="Borrowing History & Pending Fines")
        tabs.add(payments_tab, text="Fine Clearance History")

        loans = ttk.Treeview(
            loans_tab, columns=("id", "book", "issue", "due", "returned", "status", "pending", "fine_status"),
            show="headings", selectmode="browse"
        )
        for key, label in (("id", "Record"), ("book", "Book"), ("issue", "Issue Date"),
                           ("due", "Due Date"), ("returned", "Return Date"), ("status", "Loan"),
                           ("pending", "Pending ₹"), ("fine_status", "Fine")):
            loans.heading(key, text=label)
        loans.column("book", width=160)
        loans.pack(fill="both", expand=True)
        clear_button = tk.Button(loans_tab, text="Mark Selected Fine Paid / Cleared", state="disabled",
                                 bg=SECONDARY_BUTTON, fg=SECONDARY_TEXT, disabledforeground=SECONDARY_TEXT,
                                 activebackground=HOVER_BG, activeforeground=PRIMARY_TEXT, bd=0, padx=12, pady=5)
        clear_button.pack(anchor="e", pady=6)

        payments = ttk.Treeview(
            payments_tab, columns=("date", "book", "amount", "status", "admin"),
            show="headings", height=12
        )
        for key, label in (("date", "Clearance Date"), ("book", "Book"), ("amount", "Amount ₹"),
                           ("status", "Status"), ("admin", "Recorded By")):
            payments.heading(key, text=label)
        payments.column("book", width=190)
        payments.pack(fill="both", expand=True)

        selected_student_id = None

        def refresh_student(event=None):
            nonlocal selected_student_id
            selection = roster.selection()
            if not selection:
                return
            selected_student_id = int(roster.item(selection[0], "values")[0])
            member = get_member(username, selected_student_id)
            profile_label.config(text=(
                f"{member['full_name']}  |  Roll: {member['roll_number'] or 'Not provided'}  |  "
                f"Username: {member['username']}  |  Email: {member['email']}  |  "
                f"Active loans: {member['active_loans']}"
            ))
            for tree in (loans, payments):
                tree.delete(*tree.get_children())
            student_loans = get_borrow_records(username, user_id=selected_student_id, limit=10000)
            for row in student_loans:
                loans.insert("", "end", values=(
                    row["id"], row["title"], row["borrow_date"], row["due_date"],
                    row["return_date"] or "-", row["status"],
                    f"₹{row['pending_fine']:.2f}", row["fine_status"]
                ))
            roster_values = list(roster.item(selection[0], "values"))
            roster_values[5] = f"₹{sum(row['pending_fine'] for row in student_loans):.2f}"
            roster.item(selection[0], values=roster_values)
            for row in get_fine_history(username, user_id=selected_student_id):
                payments.insert("", "end", values=(
                    row["paid_at"], row["title"], f"₹{row['amount']:.2f}",
                    row["status"], row["admin_username"]
                ))
            clear_button.config(state="normal")

        def clear_selected_fine():
            selection = loans.selection()
            if not selection:
                messagebox.showwarning("Select Fine", "Select a returned loan with a pending fine.")
                return
            values = loans.item(selection[0], "values")
            if values[7] != "PENDING" or values[5] != "RETURNED":
                messagebox.showinfo("No Pending Fine", "Only a returned loan with an outstanding fine can be cleared.")
                return
            if not messagebox.askyesno(
                "Confirm Offline Payment",
                f"Confirm that ₹{values[6][1:]} was received offline?"
            ):
                return
            try:
                clear_fine(username, int(values[0]))
                refresh_student()
            except ValidationError as error:
                messagebox.showerror("Fine Not Cleared", str(error))

        clear_button.config(command=clear_selected_fine)
        roster.bind("<<TreeviewSelect>>", refresh_student)
        members, _ = get_all_members(username, role="student", limit=10000)
        for row in members:
            roster.insert("", "end", values=(
                row["id"], row["roll_number"] or "-", row["full_name"],
                row["username"], row["active_loans"], f"₹{row['pending_fine']:.2f}"
            ))
        if members:
            first = roster.get_children()[0]
            roster.selection_set(first)
            refresh_student()

    def render_student_profile_view(self):
        self.clear_content()
        username = self.current_user["username"]
        profile = get_student_profile(username)
        records = get_borrow_records(username, limit=10000)
        payments = get_fine_history(username)
        pending_total = round(sum(row["pending_fine"] for row in records), 2)
        bg = MAIN_BG
        card_bg = SURFACE_BG
        fg = PRIMARY_TEXT

        tk.Label(self.content_area, text="My Library Profile",
                 font=("Helvetica", 14, "bold"), bg=bg, fg=fg).pack(anchor="w", pady=(0, 10))

        profile_card = tk.Frame(self.content_area, bg=card_bg, padx=16, pady=12)
        profile_card.pack(fill="x", pady=(0, 12))
        tk.Label(profile_card, text=profile["full_name"], bg=card_bg, fg=fg,
                 font=("Helvetica", 12, "bold")).grid(row=0, column=0, columnspan=2, sticky="w")
        profile_items = (
            ("Roll number", profile["roll_number"] or "Not provided"),
            ("Username", profile["username"]),
            ("Email", profile["email"]),
            ("Pending fine", f"₹{pending_total:.2f}"),
        )
        for index, (label, value) in enumerate(profile_items):
            row = 1 + index // 2
            column = (index % 2) * 2
            profile_card.grid_columnconfigure(column + 1, weight=1)
            tk.Label(profile_card, text=f"{label}:", bg=card_bg, fg=SECONDARY_TEXT,
                     font=("Helvetica", 9)).grid(row=row, column=column, sticky="w", padx=(0, 6), pady=(8, 0))
            tk.Label(profile_card, text=value, bg=card_bg, fg=fg,
                     font=("Helvetica", 10, "bold")).grid(row=row, column=column + 1, sticky="w", pady=(8, 0))

        tk.Label(self.content_area, text="Pending Fines", bg=bg, fg=fg,
                 font=("Helvetica", 11, "bold")).pack(anchor="w", pady=(0, 4))
        fine_frame = tk.Frame(self.content_area, bg=bg)
        fine_frame.pack(fill="x", pady=(0, 10))
        fine_frame.grid_columnconfigure(0, weight=1)
        fine_tree = ttk.Treeview(fine_frame, columns=("book", "due", "returned", "amount", "status"),
                                 show="headings", height=5)
        widths = (("book", "Book", 250), ("due", "Due Date", 120), ("returned", "Return Date", 120),
                  ("amount", "Pending Fine", 110), ("status", "Status", 100))
        for key, label, width in widths:
            fine_tree.heading(key, text=label, anchor="w")
            fine_tree.column(key, width=width, minwidth=90, anchor="w", stretch=True)
        fine_tree.grid(row=0, column=0, sticky="ew")
        fine_scroll = ttk.Scrollbar(fine_frame, orient="vertical", command=fine_tree.yview)
        fine_tree.configure(yscrollcommand=fine_scroll.set)
        fine_scroll.grid(row=0, column=1, sticky="ns")

        fine_rows = [row for row in records if row["estimated_fine"] > 0]
        if not fine_rows:
            tk.Label(fine_frame, text="No pending fines.", bg=bg, fg=SECONDARY_TEXT,
                     font=("Helvetica", 9)).grid(row=1, column=0, sticky="w", pady=(4, 0))
        for row in fine_rows:
            fine_tree.insert("", "end", values=(row["title"], str(row["due_date"])[0:10],
                                                 (row["return_date"] or "-")[0:10],
                                                 f"₹{row['pending_fine']:.2f}", row["fine_status"]))

        tk.Label(self.content_area, text="Fine Clearance History", bg=bg, fg=fg,
                 font=("Helvetica", 11, "bold")).pack(anchor="w", pady=(0, 4))
        history_frame = tk.Frame(self.content_area, bg=bg)
        history_frame.pack(fill="both", expand=True)
        history_frame.grid_columnconfigure(0, weight=1)
        history_frame.grid_rowconfigure(0, weight=1)
        history = ttk.Treeview(history_frame, columns=("date", "book", "amount", "status"),
                               show="headings", height=min(7, max(3, len(payments))))
        for key, label, width in (("date", "Clearance Date", 150), ("book", "Book", 260),
                                  ("amount", "Amount", 110), ("status", "Status", 100)):
            history.heading(key, text=label, anchor="w")
            history.column(key, width=width, minwidth=90, anchor="w", stretch=True)
        history.grid(row=0, column=0, sticky="nsew")
        history_scroll = ttk.Scrollbar(history_frame, orient="vertical", command=history.yview)
        history.configure(yscrollcommand=history_scroll.set)
        history_scroll.grid(row=0, column=1, sticky="ns")
        if not payments:
            tk.Label(history_frame, text="No fine clearance history.", bg=bg, fg=SECONDARY_TEXT,
                     font=("Helvetica", 9)).grid(row=1, column=0, sticky="w", pady=(4, 0))
        for row in payments:
            history.insert("", "end", values=(str(row["paid_at"])[0:10], row["title"],
                                               f"₹{row['amount']:.2f}", row["status"]))

import os

# Check for tkinter availability early
try:
    import tkinter as tk
    from tkinter import ttk, messagebox
    TK_AVAILABLE = True
except ImportError:
    TK_AVAILABLE = False

try:
    import customtkinter as ctk
    CTK_AVAILABLE = True
except ImportError:
    CTK_AVAILABLE = False

from database import init_db
from auth import (
    authenticate_user, register_user, reset_password,
    get_pending_admin_requests, decide_admin_request,
    log_audit_trail, ValidationError
)
from sqc_analysis import generate_sqc_chart
from library_service import (
    search_books, get_all_categories, add_book, update_book, delete_book,
    issue_book, return_book, get_borrow_records, get_all_members, get_member, get_book,
    get_active_loans, get_dashboard_metrics, get_fine_history,
    get_student_profile, clear_fine, get_audit_logs
)


MAIN_BG = "#E5E5E2"
SIDEBAR_BG = "#252525"
SIDEBAR_TEXT = "#F5F2EA"
SIDEBAR_SECONDARY = "#B8B8B3"
SURFACE_BG = "#F5F2EA"
INPUT_BG = "#FAF9F5"
PRIMARY_TEXT = "#242424"
SECONDARY_TEXT = "#686868"
BORDER_COLOR = "#D2D1CB"
CHARCOAL = "#292929"
PRIMARY_BUTTON_TEXT = "#F5F2EA"
SECONDARY_BUTTON = "#E3E1DB"
HOVER_BG = "#E9E7E1"
SIDEBAR_HOVER = "#383838"


class LibraryApp(_LibraryPanelViews):
    def __init__(self, root):
        self.root = root
        self.current_user = None

        if CTK_AVAILABLE:
            ctk.set_appearance_mode("Light")
            ctk.set_default_color_theme("blue")
            self.root.title("Library Management System")
            self.root.geometry("1050x680")
            self.root.minsize(900, 600)
        else:
            self.root.title("Library Management System")
            self.root.geometry("1050x680")

        self.root.option_add("*Background", MAIN_BG)
        self.root.option_add("*Foreground", PRIMARY_TEXT)
        self.root.option_add("*Entry.Background", INPUT_BG)
        self.root.option_add("*Entry.Foreground", PRIMARY_TEXT)
        self.root.option_add("*Entry.InsertBackground", PRIMARY_TEXT)
        self.root.option_add("*Text.Background", INPUT_BG)
        self.root.option_add("*Text.Foreground", PRIMARY_TEXT)
        self.root.option_add("*Frame.Background", MAIN_BG)
        self.root.option_add("*Label.Background", MAIN_BG)
        self.root.option_add("*Label.Foreground", PRIMARY_TEXT)
        self.root.option_add("*Button.Background", SECONDARY_BUTTON)
        self.root.option_add("*Button.Foreground", PRIMARY_TEXT)
        self.root.option_add("*Radiobutton.Background", SURFACE_BG)
        self.root.option_add("*Radiobutton.Foreground", PRIMARY_TEXT)
        self.root.option_add("*Checkbutton.Background", SURFACE_BG)
        self.root.option_add("*Checkbutton.Foreground", PRIMARY_TEXT)
        self.root.option_add("*TCombobox*Listbox.background", INPUT_BG)
        self.root.option_add("*TCombobox*Listbox.foreground", PRIMARY_TEXT)
        self.root.option_add("*TCombobox*Listbox.selectBackground", HOVER_BG)
        self.root.option_add("*TCombobox*Listbox.selectForeground", PRIMARY_TEXT)

        style = ttk.Style(self.root)
        style.theme_use("clam")
        style.configure("TNotebook", background=MAIN_BG, borderwidth=0)
        style.configure("TNotebook.Tab", background=SECONDARY_BUTTON, foreground=PRIMARY_TEXT,
                        padding=(14, 8), borderwidth=0)
        style.map("TNotebook.Tab", background=[("selected", SURFACE_BG)], foreground=[("selected", PRIMARY_TEXT)])
        style.configure("Treeview", background=SURFACE_BG, foreground=PRIMARY_TEXT,
                        fieldbackground=SURFACE_BG, borderwidth=0, rowheight=30,
                        font=("Helvetica", 9))
        style.configure("Treeview.Heading", background=SECONDARY_BUTTON, foreground=PRIMARY_TEXT,
                        relief="flat", borderwidth=0, font=("Helvetica", 9, "bold"))
        style.map("Treeview", background=[("selected", HOVER_BG)], foreground=[("selected", PRIMARY_TEXT)])
        style.configure("TCombobox", fieldbackground=INPUT_BG, background=INPUT_BG,
                        foreground=PRIMARY_TEXT, arrowcolor=PRIMARY_TEXT, borderwidth=1,
                        relief="flat")
        style.map("TCombobox",
                  fieldbackground=[("readonly", INPUT_BG), ("disabled", SECONDARY_BUTTON)],
                  foreground=[("readonly", PRIMARY_TEXT), ("disabled", SECONDARY_TEXT)],
                  selectbackground=[("readonly", HOVER_BG)])

        self.main_container = tk.Frame(self.root, bg=MAIN_BG)
        self.main_container.pack(fill="both", expand=True)

        self.show_login_view()

    def clear_container(self):
        for widget in self.main_container.winfo_children():
            widget.destroy()

    # =========================================================================
    # LOGIN / AUTHENTICATION VIEW
    # =========================================================================
    def show_login_view(self):
        self.clear_container()

        bg_color = MAIN_BG
        card_bg = SURFACE_BG
        text_color = PRIMARY_TEXT
        subtext_color = SECONDARY_TEXT

        self.main_container.configure(bg=bg_color)

        # Center frame
        center_frame = tk.Frame(self.main_container, bg=bg_color)
        center_frame.place(relx=0.5, rely=0.5, anchor="center")

        # Title Card
        title_label = tk.Label(
            center_frame,
            text="Library Management System",
            font=("Helvetica", 18, "bold"),
            bg=bg_color,
            fg=text_color
        )
        title_label.pack(pady=(0, 4))

        # Login Form Card
        card = tk.Frame(center_frame, bg=card_bg, padx=32, pady=28, relief="flat", bd=1)
        card.pack(fill="both", expand=True)

        # Role Selector
        tk.Label(card, text="Role", font=("Helvetica", 10, "bold"), bg=card_bg, fg=text_color).pack(anchor="w", pady=(0, 2))
        self.role_var = tk.StringVar(value="student")
        role_frame = tk.Frame(card, bg=card_bg)
        role_frame.pack(fill="x", pady=(0, 10))

        tk.Radiobutton(
            role_frame, text="Student", variable=self.role_var, value="student",
            bg=card_bg, fg=text_color, selectcolor=card_bg, activebackground=card_bg
        ).pack(side="left", padx=(0, 20))
        tk.Radiobutton(
            role_frame, text="Admin", variable=self.role_var, value="admin",
            bg=card_bg, fg=text_color, selectcolor=card_bg, activebackground=card_bg
        ).pack(side="left")

        # Username
        tk.Label(card, text="Username", font=("Helvetica", 10, "bold"), bg=card_bg, fg=text_color).pack(anchor="w", pady=(5, 2))
        self.username_entry = tk.Entry(card, font=("Helvetica", 11), width=32, bg=INPUT_BG, fg=PRIMARY_TEXT,
                                       insertbackground=PRIMARY_TEXT, relief="flat", highlightthickness=1,
                                       highlightbackground=BORDER_COLOR, highlightcolor=PRIMARY_TEXT)
        self.username_entry.pack(pady=(0, 10), ipady=4)
        self.username_entry.insert(0, "student1")

        # Password
        tk.Label(card, text="Password", font=("Helvetica", 10, "bold"), bg=card_bg, fg=text_color).pack(anchor="w", pady=(5, 2))
        self.password_entry = tk.Entry(card, show="•", font=("Helvetica", 11), width=32, bg=INPUT_BG,
                                       fg=PRIMARY_TEXT, insertbackground=PRIMARY_TEXT, relief="flat", highlightthickness=1,
                                       highlightbackground=BORDER_COLOR, highlightcolor=PRIMARY_TEXT)
        self.password_entry.pack(pady=(0, 5), ipady=4)
        self.password_entry.insert(0, "student123")

        # Show password toggle
        self.show_pw_var = tk.BooleanVar(value=False)
        def toggle_password():
            self.password_entry.config(show="" if self.show_pw_var.get() else "•")

        tk.Checkbutton(
            card, text="Show password", variable=self.show_pw_var, command=toggle_password,
            bg=card_bg, fg=subtext_color, selectcolor=card_bg, activebackground=card_bg, font=("Helvetica", 9)
        ).pack(anchor="w", pady=(0, 12))

        # Status Message
        self.login_status = tk.Label(card, text="", font=("Helvetica", 9), bg=card_bg, fg=SECONDARY_TEXT)
        self.login_status.pack(pady=(0, 8))

        # Login Button
        login_btn = tk.Button(
            card, text="Sign In", font=("Helvetica", 11, "bold"),
            bg=CHARCOAL, fg=SURFACE_BG, activebackground=PRIMARY_TEXT, activeforeground=SURFACE_BG,
            width=28, height=1, cursor="hand2", bd=0, command=self.handle_login
        )
        login_btn.pack(pady=(0, 10))

        # Secondary Links (Register & Reset)
        links_frame = tk.Frame(card, bg=card_bg)
        links_frame.pack(fill="x", pady=(5, 0))

        register_btn = tk.Button(
            links_frame, text="Create Account", font=("Helvetica", 9, "underline"),
            bg=card_bg, fg=SECONDARY_TEXT, bd=0, cursor="hand2", command=self.open_register_dialog
        )
        register_btn.pack(side="left")

        reset_btn = tk.Button(
            links_frame, text="Forgot Password?", font=("Helvetica", 9, "underline"),
            bg=card_bg, fg=subtext_color, bd=0, cursor="hand2", command=self.open_reset_dialog
        )
        reset_btn.pack(side="right")

    def handle_login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        role = self.role_var.get()

        user = authenticate_user(username, password, expected_role=role)
        if user:
            self.current_user = user
            if user["role"] == "admin":
                self.show_admin_panel()
            else:
                self.show_student_panel()
        else:
            self.login_status.config(text="Invalid credentials, inactive account, or role mismatch.", fg=SECONDARY_TEXT)

    def open_register_dialog(self):
        win = tk.Toplevel(self.root)
        win.title("Register New Account")
        win.geometry("380x470")
        win.resizable(False, False)

        bg = SURFACE_BG
        fg = PRIMARY_TEXT
        win.configure(bg=bg)

        tk.Label(win, text="Create Library Account", font=("Helvetica", 14, "bold"), bg=bg, fg=fg).pack(pady=(15, 10))

        frame = tk.Frame(win, bg=bg, padx=20)
        frame.pack(fill="both", expand=True)

        tk.Label(frame, text="Full Name", bg=bg, fg=fg, font=("Helvetica", 9, "bold")).pack(anchor="w")
        name_ent = tk.Entry(frame, width=32, font=("Helvetica", 10), bg=INPUT_BG, fg=PRIMARY_TEXT,
                            insertbackground=PRIMARY_TEXT, relief="flat", highlightthickness=1,
                            highlightbackground=BORDER_COLOR, highlightcolor=PRIMARY_TEXT)
        name_ent.pack(pady=(2, 8))

        tk.Label(frame, text="Username (3-20 chars)", bg=bg, fg=fg, font=("Helvetica", 9, "bold")).pack(anchor="w")
        user_ent = tk.Entry(frame, width=32, font=("Helvetica", 10), bg=INPUT_BG, fg=PRIMARY_TEXT, insertbackground=PRIMARY_TEXT, relief="flat", highlightthickness=1, highlightbackground=BORDER_COLOR, highlightcolor=PRIMARY_TEXT)
        user_ent.pack(pady=(2, 8))

        tk.Label(frame, text="Account Role", bg=bg, fg=fg, font=("Helvetica", 9, "bold")).pack(anchor="w")
        role_var = tk.StringVar(value="student")
        role_frame = tk.Frame(frame, bg=bg)
        role_frame.pack(fill="x", pady=(2, 8))
        tk.Radiobutton(role_frame, text="Student", variable=role_var, value="student", bg=bg, fg=fg,
                       selectcolor=bg, activebackground=bg).pack(side="left", padx=(0, 16))
        tk.Radiobutton(role_frame, text="Admin", variable=role_var, value="admin", bg=bg, fg=fg,
                       selectcolor=bg, activebackground=bg).pack(side="left")

        roll_label = tk.Label(frame, text="Roll Number", bg=bg, fg=fg, font=("Helvetica", 9, "bold"))
        roll_label.pack(anchor="w")
        roll_ent = tk.Entry(frame, width=32, font=("Helvetica", 10), bg=INPUT_BG, fg=PRIMARY_TEXT,
                            insertbackground=PRIMARY_TEXT, relief="flat", highlightthickness=1,
                            highlightbackground=BORDER_COLOR, highlightcolor=PRIMARY_TEXT)
        roll_ent.pack(pady=(2, 8))

        def update_role_fields():
            if role_var.get() == "admin":
                roll_label.pack_forget()
                roll_ent.pack_forget()
                win.geometry("380x430")
            else:
                roll_label.pack(anchor="w")
                roll_ent.pack(pady=(2, 8))
                win.geometry("380x470")

        role_frame.children[list(role_frame.children)[0]].config(command=update_role_fields)
        role_frame.children[list(role_frame.children)[1]].config(command=update_role_fields)

        tk.Label(frame, text="Email Address", bg=bg, fg=fg, font=("Helvetica", 9, "bold")).pack(anchor="w")
        email_ent = tk.Entry(frame, width=32, font=("Helvetica", 10), bg=INPUT_BG, fg=PRIMARY_TEXT, insertbackground=PRIMARY_TEXT, relief="flat", highlightthickness=1, highlightbackground=BORDER_COLOR, highlightcolor=PRIMARY_TEXT)
        email_ent.pack(pady=(2, 8))

        tk.Label(frame, text="Password (min 6 chars)", bg=bg, fg=fg, font=("Helvetica", 9, "bold")).pack(anchor="w")
        pw_ent = tk.Entry(frame, show="•", width=32, font=("Helvetica", 10), bg=INPUT_BG, fg=PRIMARY_TEXT, insertbackground=PRIMARY_TEXT, relief="flat", highlightthickness=1, highlightbackground=BORDER_COLOR, highlightcolor=PRIMARY_TEXT)
        pw_ent.pack(pady=(2, 8))

        err_label = tk.Label(frame, text="", bg=bg, fg=SECONDARY_TEXT, font=("Helvetica", 8))
        err_label.pack(pady=(0, 5))

        def submit_reg():
            try:
                register_user(
                    username=user_ent.get(),
                    password=pw_ent.get(),
                    full_name=name_ent.get(),
                    email=email_ent.get(),
                    role=role_var.get(),
                    roll_number=roll_ent.get() if role_var.get() == "student" else None
                )
                if role_var.get() == "admin":
                    messagebox.showinfo("Approval Pending", "Admin request submitted. The Default Admin must approve it before login is allowed.")
                else:
                    messagebox.showinfo("Success", "Student account created successfully! You may now log in.")
                win.destroy()
            except ValidationError as e:
                err_label.config(text=str(e))

        tk.Button(frame, text="Register", bg=CHARCOAL, fg=SURFACE_BG, font=("Helvetica", 10, "bold"),
                  command=submit_reg, width=20, cursor="hand2").pack(pady=10)

    def open_reset_dialog(self):
        win = tk.Toplevel(self.root)
        win.title("Password Reset")
        win.geometry("380x350")
        win.resizable(False, False)

        bg = SURFACE_BG
        fg = PRIMARY_TEXT
        win.configure(bg=bg)

        tk.Label(win, text="Self-Service Password Reset", font=("Helvetica", 13, "bold"), bg=bg, fg=fg).pack(pady=(15, 10))

        frame = tk.Frame(win, bg=bg, padx=20)
        frame.pack(fill="both", expand=True)

        tk.Label(frame, text="Username", bg=bg, fg=fg, font=("Helvetica", 9, "bold")).pack(anchor="w")
        user_ent = tk.Entry(frame, width=32, font=("Helvetica", 10), bg=INPUT_BG, fg=PRIMARY_TEXT, insertbackground=PRIMARY_TEXT, relief="flat", highlightthickness=1, highlightbackground=BORDER_COLOR, highlightcolor=PRIMARY_TEXT)
        user_ent.pack(pady=(2, 8))

        tk.Label(frame, text="Registered Email", bg=bg, fg=fg, font=("Helvetica", 9, "bold")).pack(anchor="w")
        email_ent = tk.Entry(frame, width=32, font=("Helvetica", 10), bg=INPUT_BG, fg=PRIMARY_TEXT, insertbackground=PRIMARY_TEXT, relief="flat", highlightthickness=1, highlightbackground=BORDER_COLOR, highlightcolor=PRIMARY_TEXT)
        email_ent.pack(pady=(2, 8))

        tk.Label(frame, text="New Password", bg=bg, fg=fg, font=("Helvetica", 9, "bold")).pack(anchor="w")
        pw_ent = tk.Entry(frame, show="•", width=32, font=("Helvetica", 10), bg=INPUT_BG, fg=PRIMARY_TEXT, insertbackground=PRIMARY_TEXT, relief="flat", highlightthickness=1, highlightbackground=BORDER_COLOR, highlightcolor=PRIMARY_TEXT)
        pw_ent.pack(pady=(2, 8))

        err_label = tk.Label(frame, text="", bg=bg, fg=SECONDARY_TEXT, font=("Helvetica", 8))
        err_label.pack(pady=(0, 5))

        def submit_reset():
            try:
                reset_password(user_ent.get(), email_ent.get(), pw_ent.get())
                messagebox.showinfo("Success", "Password updated successfully!")
                win.destroy()
            except ValidationError as e:
                err_label.config(text=str(e))

        tk.Button(frame, text="Update Password", bg=CHARCOAL, fg=SURFACE_BG, font=("Helvetica", 10, "bold"),
                  command=submit_reset, width=20, cursor="hand2").pack(pady=10)

    # =========================================================================
    # MAIN DASHBOARD VIEW
    # =========================================================================
    def show_admin_panel(self):
        if not self.current_user or self.current_user["role"] != "admin":
            self.show_login_view()
            return
        self.show_dashboard_view("admin")

    def show_student_panel(self):
        if not self.current_user or self.current_user["role"] != "student":
            self.show_login_view()
            return
        self.show_dashboard_view("student")

    def show_dashboard_view(self, panel_role):
        self.clear_container()

        bg_color = MAIN_BG
        sidebar_bg = SIDEBAR_BG
        header_bg = SURFACE_BG
        text_color = PRIMARY_TEXT
        accent_color = SECONDARY_TEXT

        self.main_container.configure(bg=bg_color)

        # Top Bar
        top_bar = tk.Frame(self.main_container, bg=header_bg, height=52)
        top_bar.pack(fill="x", side="top")
        top_bar.pack_propagate(False)

        role_badge = "ADMIN" if self.current_user["role"] == "admin" else "STUDENT"
        title_text = f"Library Management System  |  {role_badge}: {self.current_user['full_name']} (@{self.current_user['username']})"
        tk.Label(top_bar, text=title_text, font=("Helvetica", 11, "bold"), bg=header_bg, fg=text_color).pack(side="left", padx=16)

        logout_btn = tk.Button(
            top_bar, text="Logout", font=("Helvetica", 9, "bold"),
            bg=CHARCOAL, fg=SURFACE_BG, bd=0, padx=12, pady=4, cursor="hand2",
            command=self.logout
        )
        logout_btn.pack(side="right", padx=16)

        # Body Frame (Sidebar + Content)
        body_frame = tk.Frame(self.main_container, bg=bg_color)
        body_frame.pack(fill="both", expand=True)
        body_frame.grid_rowconfigure(0, weight=1)
        body_frame.grid_columnconfigure(0, minsize=210, weight=0)
        body_frame.grid_columnconfigure(1, weight=1)

        # Sidebar
        sidebar = tk.Frame(body_frame, bg=sidebar_bg, width=210)
        sidebar.grid(row=0, column=0, sticky="ns")
        sidebar.pack_propagate(False)

        tk.Label(sidebar, text="NAVIGATION", font=("Helvetica", 9, "bold"), bg=sidebar_bg, fg=SIDEBAR_SECONDARY).pack(anchor="w", padx=16, pady=(16, 8))

        # Dynamic Content View
        self.content_area = tk.Frame(body_frame, bg=bg_color)
        self.content_area.grid(row=0, column=1, sticky="nsew", padx=12, pady=12)

        nav_buttons = []

        def make_nav_btn(text, cmd):
            def activate():
                for nav_button in nav_buttons:
                    nav_button.configure(bg=sidebar_bg, fg=SIDEBAR_TEXT)
                button.configure(bg=SIDEBAR_HOVER, fg=SIDEBAR_TEXT)
                cmd()

            button = tk.Button(
                sidebar, text=text, font=("Helvetica", 10),
                bg=sidebar_bg, fg=SIDEBAR_TEXT, bd=0, activebackground=SIDEBAR_HOVER, activeforeground=SIDEBAR_TEXT,
                anchor="w", padx=16, pady=9, cursor="hand2", command=activate
            )
            nav_buttons.append(button)
            if len(nav_buttons) == 1:
                button.configure(bg=SIDEBAR_HOVER)
            return button

        if panel_role == "admin":
            make_nav_btn("Admin Dashboard", self.render_admin_dashboard_view).pack(fill="x")
            make_nav_btn("Book Inventory", self.render_catalog_view).pack(fill="x")
            make_nav_btn("Students & Fines", self.render_admin_students_view).pack(fill="x")
            make_nav_btn("All Loans", self.render_borrows_view).pack(fill="x")
            tk.Label(sidebar, text="ADMIN TOOLS", font=("Helvetica", 9, "bold"), bg=sidebar_bg, fg=SIDEBAR_SECONDARY).pack(anchor="w", padx=16, pady=(16, 8))
            make_nav_btn("Add New Book", self.render_add_book_view).pack(fill="x")
            make_nav_btn("Audit Trail (Q04)", self.render_audit_view).pack(fill="x")
            if self.current_user.get("is_default_admin"):
                make_nav_btn("Admin Approvals", self.render_admin_approvals_view).pack(fill="x")
            self.render_admin_dashboard_view()
        else:
            make_nav_btn("Available Books", self.render_catalog_view).pack(fill="x")
            make_nav_btn("My Borrowing", self.render_borrows_view).pack(fill="x")
            make_nav_btn("My Profile & Fines", self.render_student_profile_view).pack(fill="x")
            self.render_catalog_view()

    def logout(self):
        log_audit_trail(self.current_user["username"], "LOGOUT", "User logged out.")
        self.current_user = None
        self.show_login_view()

    def clear_content(self):
        for widget in self.content_area.winfo_children():
            widget.destroy()

    def render_admin_approvals_view(self):
        self.clear_content()
        bg = MAIN_BG
        fg = PRIMARY_TEXT

        if not self.current_user or not self.current_user.get("is_default_admin"):
            tk.Label(self.content_area, text="Admin approval access is restricted.", bg=bg, fg=fg).pack(anchor="w")
            return

        tk.Label(self.content_area, text="Pending Admin Approvals", font=("Helvetica", 14, "bold"), bg=bg, fg=fg).pack(anchor="w", pady=(0, 10))
        table_frame = tk.Frame(self.content_area, bg=bg)
        table_frame.pack(fill="both", expand=True)

        tree = ttk.Treeview(table_frame, columns=("id", "username", "name", "email", "requested"), show="headings", selectmode="browse")
        for key, label in (("id", "Request ID"), ("username", "Username"), ("name", "Full Name"), ("email", "Email"), ("requested", "Requested")):
            tree.heading(key, text=label, anchor="w")
        tree.column("id", width=80, minwidth=70, anchor="center", stretch=False)
        tree.column("username", width=140, minwidth=110, anchor="w", stretch=True)
        tree.column("name", width=180, minwidth=130, anchor="w", stretch=True)
        tree.column("email", width=220, minwidth=150, anchor="w", stretch=True)
        tree.column("requested", width=150, minwidth=120, anchor="w", stretch=False)
        tree.pack(side="left", fill="both", expand=True)

        def refresh_requests():
            tree.delete(*tree.get_children())
            try:
                requests = get_pending_admin_requests(self.current_user["username"])
            except ValidationError as error:
                messagebox.showerror("Access Denied", str(error))
                return
            if not requests:
                tk.Label(table_frame, text="No pending admin requests.", bg=bg, fg=SECONDARY_TEXT,
                         font=("Helvetica", 9)).pack(anchor="w", pady=(6, 0))
            for request in requests:
                tree.insert("", "end", values=(request["id"], request["username"], request["full_name"],
                                                request["email"], str(request["requested_at"])[0:19]))

        def decide(approve):
            selected = tree.selection()
            if not selected:
                messagebox.showwarning("Select Request", "Select a pending admin request first.")
                return
            request_id = int(tree.item(selected[0], "values")[0])
            username = tree.item(selected[0], "values")[1]
            action = "approve" if approve else "reject"
            if not messagebox.askyesno("Confirm Decision", f"{action.title()} the admin account '{username}'?"):
                return
            try:
                result = decide_admin_request(self.current_user["username"], request_id, approve)
                messagebox.showinfo("Request Updated", f"Admin account '{result['username']}' was {'approved' if approve else 'rejected'}.")
                refresh_requests()
            except ValidationError as error:
                messagebox.showerror("Decision Failed", str(error))

        actions = tk.Frame(self.content_area, bg=bg, pady=8)
        actions.pack(fill="x")
        tk.Button(actions, text="Approve", bg=CHARCOAL, fg=SURFACE_BG, bd=0, padx=14, pady=6,
                  command=lambda: decide(True)).pack(side="left", padx=(0, 8))
        tk.Button(actions, text="Reject", bg=SECONDARY_BUTTON, fg=PRIMARY_TEXT, bd=0, padx=14, pady=6,
                  command=lambda: decide(False)).pack(side="left")
        refresh_requests()

    # =========================================================================
    # VIEW: BOOK CATALOG
    # =========================================================================
    def render_catalog_view(self):
        self.clear_content()

        bg = MAIN_BG
        card_bg = SURFACE_BG
        fg = PRIMARY_TEXT

        # Search Controls Bar
        control_frame = tk.Frame(self.content_area, bg=card_bg, padx=12, pady=10)
        control_frame.pack(fill="x", pady=(0, 10))

        tk.Label(control_frame, text="Search Catalog:", font=("Helvetica", 10, "bold"), bg=card_bg, fg=fg).pack(side="left", padx=(0, 8))

        search_entry = tk.Entry(control_frame, font=("Helvetica", 10), width=28, bg=INPUT_BG, fg=PRIMARY_TEXT,
                                insertbackground=PRIMARY_TEXT, relief="flat", highlightthickness=1,
                                highlightbackground=BORDER_COLOR, highlightcolor=PRIMARY_TEXT)
        search_entry.pack(side="left", padx=(0, 10))

        # Category Filter
        tk.Label(control_frame, text="Category:", font=("Helvetica", 9), bg=card_bg, fg=fg).pack(side="left", padx=(5, 4))
        categories = ["All"] + get_all_categories()
        cat_var = tk.StringVar(value="All")
        cat_menu = ttk.Combobox(control_frame, textvariable=cat_var, values=categories, state="readonly", width=16)
        cat_menu.pack(side="left", padx=(0, 10))

        # Latency metric badge
        latency_label = tk.Label(control_frame, text="", font=("Helvetica", 9), bg=card_bg, fg=SECONDARY_TEXT)
        latency_label.pack(side="right", padx=10)

        # Books Table Treeview
        table_frame = tk.Frame(self.content_area, bg=bg)
        table_frame.pack(fill="both", expand=True)

        columns = ("id", "title", "author", "isbn", "category", "copies")
        tree = ttk.Treeview(table_frame, columns=columns, show="headings", selectmode="browse")

        tree.heading("id", text="ID")
        tree.heading("title", text="Title")
        tree.heading("author", text="Author")
        tree.heading("isbn", text="ISBN")
        tree.heading("category", text="Category")
        tree.heading("copies", text="Available / Total")

        tree.column("id", width=45, minwidth=45, anchor="center", stretch=False)
        tree.column("title", width=260, minwidth=160, anchor="w", stretch=True)
        tree.column("author", width=180, minwidth=120, anchor="w", stretch=True)
        tree.column("isbn", width=130, minwidth=110, anchor="w", stretch=True)
        tree.column("category", width=140, minwidth=100, anchor="w", stretch=True)
        tree.column("copies", width=110, minwidth=100, anchor="center", stretch=False)

        tree_scroll = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=tree_scroll.set)

        tree.pack(side="left", fill="both", expand=True)
        tree_scroll.pack(side="right", fill="y")

        def populate_catalog():
            for item in tree.get_children():
                tree.delete(item)
            availability = "All" if self.current_user["role"] == "admin" else "Available"
            books, latency_ms = search_books(
                query=search_entry.get(),
                category=cat_var.get(),
                availability=availability,
                limit=10000
            )
            latency_label.config(text=f"⚡ Search Latency: {latency_ms:.2f} ms")
            if not books:
                tk.Label(table_frame, text="No books match the selected filters.", bg=bg,
                         fg=SECONDARY_TEXT, font=("Helvetica", 9)).pack(anchor="w", pady=(6, 0))
            else:
                for b in books:
                    tree.insert("", "end", values=(
                        b["id"], b["title"], b["author"], b["isbn"],
                        b["category"], f"{b['available_copies']} / {b['total_copies']}"
                    ))

        search_btn = tk.Button(control_frame, text="Search", bg=CHARCOAL, fg=SURFACE_BG, font=("Helvetica", 9, "bold"),
                               cursor="hand2", command=populate_catalog)
        search_btn.pack(side="left", padx=4)

        search_entry.bind("<Return>", lambda event: populate_catalog())
        cat_menu.bind("<<ComboboxSelected>>", lambda event: populate_catalog())

        # Action Bar (Issue book)
        action_bar = tk.Frame(self.content_area, bg=bg, pady=8)
        action_bar.pack(fill="x")

        loan_days_var = tk.StringVar(value="7")
        if self.current_user["role"] == "student":
            tk.Label(action_bar, text="Borrow for (days):", bg=bg, fg=fg).pack(side="left", padx=(0, 6))
            ttk.Combobox(
                action_bar, textvariable=loan_days_var, values=(1, 7, 14, 30),
                state="readonly", width=5
            ).pack(side="left", padx=(0, 10))

        def handle_issue():
            selected = tree.selection()
            if not selected:
                messagebox.showwarning("Notice", "Please select a book from the table to issue.")
                return

            book_values = tree.item(selected[0], "values")
            book_id = int(book_values[0])
            book_title = book_values[1]

            try:
                result = issue_book(
                    book_id=book_id,
                    user_id=self.current_user["id"],
                    username=self.current_user["username"],
                    loan_days=int(loan_days_var.get())
                )
                messagebox.showinfo("Success", f"'{book_title}' has been successfully issued to you!\nDue Date: {result['due_date']}")
                populate_catalog()
            except ValidationError as err:
                messagebox.showerror("Error", str(err))

        if self.current_user["role"] == "student":
            tk.Button(
                action_bar, text="Borrow Selected Book", font=("Helvetica", 10, "bold"),
                bg=CHARCOAL, fg=SURFACE_BG, bd=0, padx=14, pady=6, cursor="hand2", command=handle_issue
            ).pack(side="left")
        else:
            def selected_book_id():
                selected = tree.selection()
                if not selected:
                    messagebox.showwarning("Notice", "Select a book first.")
                    return None
                return int(tree.item(selected[0], "values")[0])

            def edit_selected_book():
                book_id = selected_book_id()
                if book_id is None:
                    return
                book = get_book(book_id)
                win = tk.Toplevel(self.root)
                win.title("Edit Book")
                win.geometry("420x390")
                fields = (("Title", "title"), ("Author", "author"), ("ISBN", "isbn"),
                          ("Category", "category"), ("Total copies", "total_copies"))
                entries = {}
                for label, key in fields:
                    tk.Label(win, text=label).pack(anchor="w", padx=18, pady=(8, 0))
                    entry = tk.Entry(win, width=48, bg=INPUT_BG, fg=PRIMARY_TEXT,
                                     insertbackground=PRIMARY_TEXT, relief="flat", highlightthickness=1,
                                     highlightbackground=BORDER_COLOR, highlightcolor=PRIMARY_TEXT)
                    entry.pack(padx=18)
                    entry.insert(0, str(book[key]))
                    entries[key] = entry

                def save_book():
                    try:
                        update_book(
                            book_id, entries["title"].get(), entries["author"].get(),
                            entries["isbn"].get(), entries["category"].get(),
                            entries["total_copies"].get(), self.current_user["username"]
                        )
                        win.destroy()
                        self.render_catalog_view()
                    except ValidationError as error:
                        messagebox.showerror("Book not updated", str(error), parent=win)

                tk.Button(win, text="Save Changes", command=save_book).pack(pady=14)

            def delete_selected_book():
                book_id = selected_book_id()
                if book_id is None:
                    return
                if not messagebox.askyesno("Delete Book", "Delete or archive this book from the inventory?"):
                    return
                try:
                    result = delete_book(book_id, self.current_user["username"])
                    messagebox.showinfo("Inventory Updated", result["status"])
                    self.render_catalog_view()
                except ValidationError as error:
                    messagebox.showerror("Book not deleted", str(error))

            tk.Button(action_bar, text="Edit Selected", command=edit_selected_book).pack(side="left", padx=4)
            tk.Button(action_bar, text="Delete Selected", command=delete_selected_book).pack(side="left", padx=4)

        populate_catalog()

    # =========================================================================
    # VIEW: BORROW RECORDS & RETURNS
    # =========================================================================
    def render_borrows_view(self):
        self.clear_content()

        bg = MAIN_BG
        card_bg = SURFACE_BG
        fg = PRIMARY_TEXT

        header_frame = tk.Frame(self.content_area, bg=card_bg, padx=12, pady=10)
        header_frame.pack(fill="x", pady=(0, 10))

        title = "My Borrowing History" if self.current_user["role"] == "student" else "All Borrowing History"
        tk.Label(header_frame, text=title, font=("Helvetica", 12, "bold"), bg=card_bg, fg=fg).pack(side="left")

        # Table
        table_frame = tk.Frame(self.content_area, bg=bg)
        table_frame.pack(fill="both", expand=True)

        columns = ("id", "user", "book_title", "borrow_date", "due_date", "return_date", "status", "fine", "fine_status")
        tree = ttk.Treeview(table_frame, columns=columns, show="headings", selectmode="browse")

        tree.heading("id", text="Record ID")
        tree.heading("user", text="User")
        tree.heading("book_title", text="Book Title")
        tree.heading("borrow_date", text="Borrow Date")
        tree.heading("due_date", text="Due Date")
        tree.heading("return_date", text="Return Date")
        tree.heading("status", text="Status")
        tree.heading("fine", text="Pending Fine (₹)")
        tree.heading("fine_status", text="Fine Status")

        tree.column("id", width=65, minwidth=55, anchor="center", stretch=False)
        tree.column("user", width=95, minwidth=85, anchor="w", stretch=False)
        tree.column("book_title", width=220, minwidth=150, anchor="w", stretch=True)
        tree.column("borrow_date", width=125, minwidth=100, anchor="w", stretch=True)
        tree.column("due_date", width=125, minwidth=100, anchor="w", stretch=True)
        tree.column("return_date", width=125, minwidth=100, anchor="w", stretch=True)
        tree.column("status", width=90, minwidth=80, anchor="center", stretch=False)
        tree.column("fine", width=110, minwidth=95, anchor="center", stretch=False)
        tree.column("fine_status", width=100, minwidth=90, anchor="center", stretch=False)

        tree_scroll = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=tree_scroll.set)

        tree.pack(side="left", fill="both", expand=True)
        tree_scroll.pack(side="right", fill="y")

        def populate_records():
            for item in tree.get_children():
                tree.delete(item)
            user_id = None if self.current_user["role"] == "admin" else self.current_user["id"]
            records = get_borrow_records(self.current_user["username"], user_id=user_id)
            if not records:
                tk.Label(table_frame, text="No borrowing records to display.", bg=bg,
                         fg=SECONDARY_TEXT, font=("Helvetica", 9)).pack(anchor="w", pady=(6, 0))
            for r in records:
                tree.insert("", "end", values=(
                    r["id"], r["username"], r["title"],
                    (r["borrow_date"] or "")[:10],
                    (r["due_date"] or "")[:10],
                    (r["return_date"] or "—")[:10],
                    r["status"], f"₹{r['pending_fine']:.2f}", r["fine_status"]
                ))

        populate_records()

        # Action: Return Book
        action_bar = tk.Frame(self.content_area, bg=bg, pady=8)
        action_bar.pack(fill="x")

        def handle_return():
            selected = tree.selection()
            if not selected:
                messagebox.showwarning("Notice", "Please select a record from the list to return.")
                return

            vals = tree.item(selected[0], "values")
            record_id = int(vals[0])
            status = vals[6]

            if status != "BORROWED":
                messagebox.showinfo("Info", "This book is already marked as RETURNED.")
                return

            try:
                res = return_book(record_id, self.current_user["username"])
                msg = f"Book '{res['title']}' returned successfully!"
                if res['fine'] > 0:
                    msg += f"\nPending fine: ₹{res['fine']:.2f}"
                messagebox.showinfo("Success", msg)
                populate_records()
            except ValidationError as err:
                messagebox.showerror("Error", str(err))

        tk.Button(
            action_bar, text="Return Selected Book", font=("Helvetica", 10, "bold"),
            bg=CHARCOAL, fg=SURFACE_BG, bd=0, padx=14, pady=6, cursor="hand2", command=handle_return
        ).pack(side="left")

    # =========================================================================
    # VIEW: ADD BOOK (ADMIN ONLY)
    # =========================================================================
    def render_add_book_view(self):
        self.clear_content()

        bg = MAIN_BG
        card_bg = SURFACE_BG
        fg = PRIMARY_TEXT

        tk.Label(self.content_area, text="Add New Book",
                 font=("Helvetica", 14, "bold"), bg=bg, fg=fg).pack(anchor="w", pady=(0, 10))

        card = tk.Frame(self.content_area, bg=card_bg, padx=24, pady=20)
        card.pack(anchor="n", fill="x", pady=(0, 10))
        card.grid_columnconfigure(0, weight=1, uniform="form")
        card.grid_columnconfigure(1, weight=1, uniform="form")

        tk.Label(card, text="Book Details", font=("Helvetica", 11, "bold"),
                 bg=card_bg, fg=fg).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 12))

        fields = (
            ("Book Title", "title", "Enter book title", 1, 0),
            ("Author", "author", "Enter author name", 1, 1),
            ("ISBN", "isbn", "Enter unique ISBN", 2, 0),
            ("Category", "category", "Enter category", 2, 1),
            ("Copies", "copies", "Number of copies", 3, 0),
        )

        entries = {}
        for label_text, key, placeholder, row, column in fields:
            tk.Label(card, text=label_text, font=("Helvetica", 9, "bold"),
                     bg=card_bg, fg=fg).grid(row=row * 2 - 1, column=column,
                                             sticky="w", padx=(0 if column == 0 else 12, 0), pady=(0, 4))
            ent = tk.Entry(card, font=("Helvetica", 10), bg=INPUT_BG, fg=PRIMARY_TEXT,
                           insertbackground=PRIMARY_TEXT, relief="flat", highlightthickness=1,
                           highlightbackground=BORDER_COLOR, highlightcolor=PRIMARY_TEXT)
            ent.grid(row=row * 2, column=column, sticky="ew",
                     padx=(0 if column == 0 else 12, 0), pady=(0, 10), ipady=5)
            if key == "copies":
                ent.insert(0, "3")
            else:
                ent.insert(0, placeholder)
                ent.config(fg=SECONDARY_TEXT)

                def clear_placeholder(event, widget=ent, text=placeholder):
                    if widget.get() == text:
                        widget.delete(0, "end")
                        widget.config(fg=PRIMARY_TEXT)

                def restore_placeholder(event, widget=ent, text=placeholder):
                    if not widget.get().strip():
                        widget.insert(0, text)
                        widget.config(fg=SECONDARY_TEXT)

                ent.bind("<FocusIn>", clear_placeholder)
                ent.bind("<FocusOut>", restore_placeholder)
            entries[key] = ent

        status_lbl = tk.Label(card, text="", font=("Helvetica", 9), bg=card_bg, fg=SECONDARY_TEXT)
        status_lbl.grid(row=7, column=0, columnspan=2, sticky="w", pady=(2, 8))

        def submit_book():
            try:
                copies_num = int(entries["copies"].get().strip())
                add_book(
                    title=entries["title"].get(),
                    author=entries["author"].get(),
                    isbn=entries["isbn"].get(),
                    category=entries["category"].get(),
                    copies=copies_num,
                    admin_user=self.current_user["username"]
                )
                messagebox.showinfo("Success", f"Book '{entries['title'].get()}' added to catalog successfully!")
                self.render_catalog_view()
            except ValueError:
                status_lbl.config(text="Copies must be a valid whole number.")
            except ValidationError as err:
                status_lbl.config(text=str(err))

        button_frame = tk.Frame(card, bg=card_bg)
        button_frame.grid(row=8, column=0, columnspan=2, sticky="w")
        tk.Button(button_frame, text="Add Book", font=("Helvetica", 10, "bold"),
                  bg=CHARCOAL, fg=PRIMARY_BUTTON_TEXT, activebackground=PRIMARY_TEXT,
                  activeforeground=PRIMARY_BUTTON_TEXT, padx=16, pady=6, cursor="hand2",
                  command=submit_book).pack(side="left")

    # =========================================================================
    # VIEW: AUDIT TRAIL (ADMIN ONLY - Q04)
    # =========================================================================
    def render_audit_view(self):
        self.clear_content()

        bg = MAIN_BG
        card_bg = SURFACE_BG
        fg = PRIMARY_TEXT

        header_frame = tk.Frame(self.content_area, bg=card_bg, padx=12, pady=10)
        header_frame.pack(fill="x", pady=(0, 10))

        tk.Label(header_frame, text="Security Audit Trail & Activity Log (Q04)", font=("Helvetica", 12, "bold"), bg=card_bg, fg=fg).pack(side="left")

        table_frame = tk.Frame(self.content_area, bg=bg)
        table_frame.pack(fill="both", expand=True)

        columns = ("id", "timestamp", "username", "action", "details")
        tree = ttk.Treeview(table_frame, columns=columns, show="headings", selectmode="browse")

        tree.heading("id", text="Log ID")
        tree.heading("timestamp", text="Timestamp")
        tree.heading("username", text="User")
        tree.heading("action", text="Action")
        tree.heading("details", text="Event Details")

        tree.column("id", width=60, minwidth=55, anchor="center", stretch=False)
        tree.column("timestamp", width=145, minwidth=120, anchor="w", stretch=False)
        tree.column("username", width=110, minwidth=90, anchor="w", stretch=False)
        tree.column("action", width=170, minwidth=120, anchor="w", stretch=False)
        tree.column("details", width=380, minwidth=180, anchor="w", stretch=True)

        tree_scroll = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=tree_scroll.set)

        tree.pack(side="left", fill="both", expand=True)
        tree_scroll.pack(side="right", fill="y")

        logs = get_audit_logs(self.current_user["username"], limit=100)
        if not logs:
            tk.Label(table_frame, text="No audit records to display.", bg=bg, fg=SECONDARY_TEXT,
                     font=("Helvetica", 9)).pack(anchor="w", pady=(6, 0))
        for log in logs:
            tree.insert("", "end", values=(
                log["id"], str(log["timestamp"])[0:19], log["username"],
                log["action"], log["details"]
            ))


def run_cli_fallback():
    """Fallback interactive CLI if running on headless server or missing Tkinter."""
    print("=" * 68)
    print("  BBAT104 TQM Library Management System (CLI Mode)")
    print("=" * 68)
    init_db()

    while True:
        print("\n1. Search Book Catalog")
        print("2. Login & Test Issue / Return")
        print("3. View SQC Quality Stats")
        print("4. Exit")
        choice = input("\nSelect an option [1-4]: ").strip()

        if choice == "1":
            q = input("Search query (or press Enter for all): ")
            books, latency = search_books(q)
            print(f"\nFound {len(books)} books (Latency: {latency:.2f} ms):")
            for b in books:
                print(f" - [{b['id']}] {b['title']} by {b['author']} (ISBN: {b['isbn']}) | Copies: {b['available_copies']}/{b['total_copies']}")
        elif choice == "2":
            u = input("Username (e.g. student1 or admin): ")
            p = input("Password: ")
            user = authenticate_user(u, p)
            if user:
                print(f"\nWelcome {user['full_name']} ({user['role']})!")
                if user['role'] == 'admin':
                    logs = get_audit_logs(u, 5)
                    print("\nRecent Audit Logs:")
                    for l in logs:
                        print(f"  [{l['timestamp']}] {l['username']}: {l['action']} - {l['details']}")
            else:
                print("Login failed.")
        elif choice == "3":
            fig, stats = generate_sqc_chart()
            print("\n--- SQC Control Chart Metrics (Q04) ---")
            for k, v in stats.items():
                print(f"  {k}: {v}")
        elif choice == "4":
            print("Exiting.")
            break


def main():
    init_db()

    if not TK_AVAILABLE:
        print("\n" + "=" * 72)
        print("[!] NOTICE: Tkinter is not installed on this Python installation.")
        print("    Install tkinter to use the desktop GUI:")
        print("        sudo apt update && sudo apt install -y python3-tk")
        print("=" * 72 + "\n")
        run_cli_fallback()
        return

    # Check for graphical display
    if not os.environ.get("DISPLAY") and not os.environ.get("WAYLAND_DISPLAY"):
        print("[!] No display found. Running in CLI mode.")
        run_cli_fallback()
        return

    root = tk.Tk()
    app = LibraryApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
