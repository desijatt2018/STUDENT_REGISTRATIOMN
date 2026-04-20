"""
models/student.py

OOP Entity class for Student. Demonstrates encapsulation:
- Private attributes (__name mangling).
- Read-only access via @property decorators (getter methods).
- Validation in __init__.
- to_dict() for decoupling from storage layer.

This follows Single Responsibility and makes the class immutable from outside.
"""

from datetime import datetime
from typing import Dict


class Student:
    """Encapsulated Student domain model."""

    def __init__(self, name: str, age: int, email: str, course: str):
        """
        Initialize with validation. Raises ValueError on bad data.
        Private attributes prevent direct external modification.
        """

        if not name or not isinstance(name, str):
            raise ValueError("Name must be a non-empty string")

        if not isinstance(age, int) or age < 16 or age > 100:
            raise ValueError("Age must be an integer between 16 and 100")

        if not email or "@" not in email:
            raise ValueError("Valid email address is required")

        if not course or not isinstance(course, str):
            raise ValueError("Course must be a non-empty string")

        self.__name = name.strip()
        self.__age = age
        self.__email = email.lower().strip()
        self.__course = course.strip()
        self.__enrollment_date = datetime.now().isoformat()

    # Properties (controlled getters) - no setters = immutable after creation

    @property
    def name(self) -> str:
        """Getter for private name attribute."""
        return self.__name

    @property
    def age(self) -> int:
        return self.__age

    @property
    def email(self) -> str:
        return self.__email

    @property
    def course(self) -> str:
        return self.__course

    @property
    def enrollment_date(self) -> str:
        return self.__enrollment_date

    def to_dict(self) -> Dict:
        """
        Convert to dictionary for persistence layer.
        Promotes loose coupling.
        """
        return {
            "name": self.name,
            "age": self.age,
            "email": self.email,
            "course": self.course,
            "enrollment_date": self.enrollment_date
        }

    def __str__(self) -> str:
        """Useful for logging and debugging."""
        return f"Student(name='{self.name}', email='{self.email}', course='{self.course}')"