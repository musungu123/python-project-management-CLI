class Person:
    """Base class representing a person."""

    def __init__(self, name):
        """Initialize a Person with a validated name."""
        self.name = name

    @property
    def name(self):
        """Return the person's name."""
        return self._name

    @name.setter
    def name(self, value):
        """Validate and set the person's name (must be non-empty)."""
        if not value or not value.strip():
            raise ValueError("Name cannot be empty.")
        self._name = value.strip()


class User(Person):
    """Represents a user who can own multiple projects."""

    _id_counter = 1

    def __init__(self, name, email="", user_id=None):
        """Initialize a User with a name, optional email, and unique ID."""
        super().__init__(name)
        if user_id is None:
            self.id = User._id_counter
            User._id_counter += 1
        else:
            self.id = user_id
            if user_id >= User._id_counter:
                User._id_counter = user_id + 1

        self.email = email
        self.projects = []

    @property
    def email(self):
        """Return the user's email address."""
        return self._email

    @email.setter
    def email(self, value):
        """Validate and set the user's email (must contain '@' if provided)."""
        if value and "@" not in value:
            raise ValueError("Email must contain '@'.")
        self._email = value.strip()

    def add_project(self, project):
        """Attach a Project object to this user's list of projects."""
        self.projects.append(project)

    def to_dict(self):
        """Convert the User and all nested projects/tasks into a dictionary for JSON storage."""
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "projects": [p.to_dict() for p in self.projects],
        }

    @classmethod
    def from_dict(cls, data, project_cls, task_cls):
        """Reconstruct a User object (and its nested projects/tasks) from a dictionary."""
        user = cls(name=data["name"], email=data.get("email", ""), user_id=data["id"])
        for p_data in data.get("projects", []):
            project = project_cls.from_dict(p_data, task_cls)
            user.add_project(project)
        return user

    def __str__(self):
        """Return a readable string representation of the User."""
        return f"User(id={self.id}, name='{self.name}', email='{self.email}')"