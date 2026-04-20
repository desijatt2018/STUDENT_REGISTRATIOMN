"""
views/student_view.py

Tkinter GUI View. Pure presentation layer.
- Form for data entry.
- Treeview for displaying records (read-only).
- Delegates all logic to Controller via callbacks.
Separation allows UI changes without touching business logic.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from typing import List, Optional


class StudentView:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("StudentReg - MVC SQLite App")
        self.root.geometry("900x600")
        root.resizable(False, False)  # Disable resize
        self.controller = None  # Set by main

        self._create_widgets()

    def set_controller(self, controller):
        """Dependency injection from main (MVC wiring)."""
        self.controller = controller

    def _create_widgets(self):
        # Form frame
        form_frame = ttk.LabelFrame(self.root, text="Student Information", padding=10)
        form_frame.pack(fill="x", padx=10, pady=10)

        ttk.Label(form_frame, text="Full Name:").grid(row=0, column=0, sticky="w")
        self.name_entry = ttk.Entry(form_frame, width=40)
        self.name_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(form_frame, text="Age:").grid(row=1, column=0, sticky="w")
        self.age_entry = ttk.Entry(form_frame, width=40)
        self.age_entry.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(form_frame, text="Email:").grid(row=2, column=0, sticky="w")
        self.email_entry = ttk.Entry(form_frame, width=40)
        self.email_entry.grid(row=2, column=1, padx=5, pady=5)

        ttk.Label(form_frame, text="Course:").grid(row=3, column=0, sticky="w")
        self.course_entry = ttk.Entry(form_frame, width=40)
        self.course_entry.grid(row=3, column=1, padx=5, pady=5)

        btn_frame = ttk.Frame(form_frame)
        btn_frame.grid(row=4, column=0, columnspan=2, pady=10)
        ttk.Button(btn_frame, text="Submit", command=self._on_submit).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Clear Form", command=self.clear_form).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Refresh List", command=self.load_students).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Delete Selected", command=self._on_delete).pack(side="left", padx=5)

        # Display area
        list_frame = ttk.LabelFrame(self.root, text="Registered Students", padding=10)
        list_frame.pack(fill="both", expand=True, padx=10, pady=10)

        columns = ("ID", "Name", "Age", "Email", "Course", "Date")
        self.tree = ttk.Treeview(list_frame, columns=columns, show="headings", height=15)

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)
        self.tree.pack(fill="both", expand=True)

        scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

    def _on_submit(self):
        """Called when Submit clicked. Delegates to Controller."""
        if self.controller:
            self.controller.handle_add_student()

    def load_students(self):
        """Refresh display. Called by Controller or button."""
        if self.controller:
            self.controller.load_students()

    def display_students(self, students: List[tuple]):
        """Populate Treeview. Clears previous data first."""
        for item in self.tree.get_children():
            self.tree.delete(item)
        for student in students:
            self.tree.insert("", "end", values=student)

    def clear_form(self):
        """Reset input fields."""
        self.name_entry.delete(0, tk.END)
        self.age_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.course_entry.delete(0, tk.END)

    def show_message(self, title: str, message: str):
        messagebox.showinfo(title, message)

    def show_error(self, title: str, message: str):
        messagebox.showerror(title, message)

    def get_selected_id(self) -> Optional[int]:
        """
        Returns the ID of the currently selected row in the Treeview.
        Returns None if no row is selected.
        Used by Controller for delete operation.
        """
        selected = self.tree.selection()
        if not selected:
            return None

        values = self.tree.item(selected[0])["values"]
        return int(values[0]) if values and len(values) > 0 else None

    def _on_delete(self):
        """Event handler for Delete button. Delegates to Controller (MVC)."""
        if self.controller:
            self.controller.handle_delete_student()

    def get_form_data(self) -> Optional[tuple]:
        """Return current form values. Called by Controller."""
        try:
            name = self.name_entry.get().strip()
            age = int(self.age_entry.get().strip())
            email = self.email_entry.get().strip()
            course = self.course_entry.get().strip()
            return name, age, email, course
        except ValueError:
            self.show_error("Input Error", "Age must be a valid integer.")
            return None