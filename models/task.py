class Task:
    """Represents a single actionable task within a project."""

    _id_counter = 1
    VALID_STATUSES = ("Pending", "In Progress", "Completed")

    def __init__(self, title, status="Pending", assigned_to="", task_id=None):
        """Initialize a Task with a title, status, optional assignee, and unique ID."""
        if task_id is None:
            self.id = Task._id_counter
            Task._id_counter += 1
        else:
            self.id = task_id
            if task_id >= Task._id_counter:
                Task._id_counter = task_id + 1

        self.title = title
        self.status = status
        self.assigned_to = assigned_to

    @property
    def status(self):
        """Return the current status of the task."""
        return self._status

    @status.setter
    def status(self, value):
        """Validate and set the task status against VALID_STATUSES."""
        if value not in self.VALID_STATUSES:
            raise ValueError(f"Status must be one of {self.VALID_STATUSES}")
        self._status = value

    def mark_complete(self):
        """Update the task's status to 'Completed'."""
        self.status = "Completed"

    def to_dict(self):
        """Convert the Task object into a dictionary for JSON storage."""
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status,
            "assigned_to": self.assigned_to,
        }

    @classmethod
    def from_dict(cls, data):
        """Reconstruct a Task object from a dictionary."""
        return cls(
            title=data["title"],
            status=data.get("status", "Pending"),
            assigned_to=data.get("assigned_to", ""),
            task_id=data["id"],
        )

    def __str__(self):
        """Return a readable string representation of the Task."""
        return f"Task(id={self.id}, title='{self.title}', status='{self.status}')"