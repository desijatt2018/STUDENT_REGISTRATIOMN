"""
main.py - Application entry point.

This module is responsible for initialising and wiring together the
Model, View, and Controller components of the application. It follows
the Model-View-Controller (MVC) architectural pattern and uses dependency
injection to supply shared dependencies to each component.

Responsibilities:
- Initialise the Tkinter root window
- Create instances of the Model, View, and Controller
- Inject dependencies between MVC components
- Trigger the initial data load
- Start and manage the application event loop
- Added logging configuration
- The Delete feature (added in database.py, student_view.py, and student_controller.py)
  is now fully integrated. No other changes required here.

This file contains no business logic and acts solely as the
composition root for the application.
"""

import tkinter as tk
import logging
from models.database import DatabaseManager
from views.student_view import StudentView
from controllers.student_controller import StudentController


# ✅ Professional logging setup
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("student_reg.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)
logger.info("=== StudentReg MVC Application Starting ===")


if __name__ == "__main__":
    root = tk.Tk()

    # Initialise MVC components
    model = DatabaseManager()
    view = StudentView(root)
    controller = StudentController(model, view)

    # Wire controller into the view
    view.set_controller(controller)

    # Initial load of any existing students
    controller.load_students()  # Includes refreshed state after deletes

    logger.info("Application GUI initialized with Delete functionality.")

    # Start the GUI event loop
    root.mainloop()

    # Clean up resources
    model.close()
    logger.info("Application shutdown complete.")