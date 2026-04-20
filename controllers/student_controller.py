"""
controllers/student_controller.py

Controller mediates between View and Model.
- Handles user events.
- Performs validation/business rules.
- Updates View based on Model results.
Follows MVC separation of concerns.
"""

from models.student import Student
from models.database import DatabaseManager
from views.student_view import StudentView
from tkinter import messagebox  # ✅ NEW IMPORT


class StudentController:
    """Orchestrates Model and View interaction."""

    def __init__(self, model: DatabaseManager, view: StudentView):
        self.__model = model  # Private (encapsulation)
        self.__view = view    # Private

    def handle_add_student(self):
        """Event handler for form submission."""

        data = self.__view.get_form_data()
        if not data:
            return

        name, age, email, course = data

        try:
            # Create Student object (validation happens here)
            student = Student(name, age, email, course)

            # Save to database
            if self.__model.insert_student(student):
                self.__view.show_message(
                    "Success",
                    f"Student {name} registered successfully!"
                )
                self.__view.clear_form()
                self.load_students()  # Refresh UI automatically
            else:
                self.__view.show_error(
                    "Database Error",
                    "Failed to save student."
                )

        except ValueError as ve:
            self.__view.show_error("Validation Error", str(ve))

        except Exception as e:
            self.__view.show_error("Error", f"An unexpected error occurred: {e}")

    def load_students(self):
        """Fetch data from Model and pass to View."""
        students = self.__model.get_all_students()
        self.__view.display_students(students)

    # ✅ NEW METHOD (DELETE WITH CONFIRMATION)
    def handle_delete_student(self):
        """
        Orchestrates the delete operation.

        - Confirms action with user
        - Retrieves selected ID from View
        - Calls Model to delete
        - Refreshes UI
        """

        student_id = self.__view.get_selected_id()

        if not student_id:
            self.__view.show_error(
                "Selection Error",
                "Please select a student record to delete."
            )
            return

        # ✅ Confirmation dialog (best practice)
        confirm = messagebox.askyesno(
            title="Confirm Deletion",
            message=f"Are you sure you want to permanently delete student ID {student_id}?\n\nThis action cannot be undone."
        )

        if not confirm:
            return

        # ✅ Perform deletion
        if self.__model.delete_student(student_id):
            self.__view.show_message(
                "Success",
                f"Student ID {student_id} deleted successfully."
            )
            self.load_students()  # Refresh table
        else:
            self.__view.show_error(
                "Delete Failed",
                "Could not delete the selected student."
            )