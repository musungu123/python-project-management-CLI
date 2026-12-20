class Project:
    """Represents a project that belongs to a user and contains multiple tasks."""

    _id_counter = 1

    def __init__(self, title, description="", due_date="", project_id=None):
        """Initialize a Project with a title, optional details, and unique ID."""
        if project_id is None:
            self.id = Project._id_counter
            Project._id_counter += 1
        else:
            self.id = project_id
            if project_id >= Project._id_counter:
                Project._id_counter = project_id + 1

        self.title = title
        self.description = description
        self.due_date = due_date
        self.tasks = []

    @property
    def title(self):
        """Return the project title."""
        return self._title

    @title.setter
    def title(self, value):
        """Validate and set the project title (must be non-empty)."""
        if not value or not value.strip():
            raise ValueError("Project title cannot be empty.")
        self._title = value.strip()

    def add_task(self, task):
        """Attach a Task object to this project's task list."""
        self.tasks.append(task)

    def to_dict(self):
        """Convert the Project and its nested tasks into a dictionary for JSON storage."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "tasks": [t.to_dict() for t in self.tasks],
        }

    @classmethod
    def from_dict(cls, data, task_cls):
        """Reconstruct a Project object and its nested tasks from a dictionary."""
        project = cls(
            title=data["title"],
            description=data.get("description", ""),
            due_date=data.get("due_date", ""),
            project_id=data["id"],
        )
        for t_data in data.get("tasks", []):
            task = task_cls.from_dict(t_data)
            project.add_task(task)
        return project

    def __str__(self):
        """Return a readable string representation of the Project."""
        return f"Project(id={self.id}, title='{self.title}', due='{self.due_date}')"