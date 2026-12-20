import os
import unittest
from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import save_data, load_data


class TestProjectCLI(unittest.TestCase):
    def setUp(self):
        self.test_file = "tests/temp_db.json"

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_user_validation(self):
        with self.assertRaises(ValueError):
            User(name="")  # Empty name should fail
        with self.assertRaises(ValueError):
            User(name="Alex", email="invalid-email")  # Missing '@'

    def test_task_completion(self):
        task = Task(title="Write tests")
        self.assertEqual(task.status, "Pending")
        task.mark_complete()
        self.assertEqual(task.status, "Completed")

    def test_storage_roundtrip(self):
        user = User(name="Jordan", email="jordan@example.com")
        proj = Project(title="Demo App", description="Test project")
        task = Task(title="Setup repo", assigned_to="Jordan")
        proj.add_task(task)
        user.add_project(proj)

        save_data([user], filepath=self.test_file)
        loaded_users = load_data(filepath=self.test_file)

        self.assertEqual(len(loaded_users), 1)
        self.assertEqual(loaded_users[0].name, "Jordan")
        self.assertEqual(loaded_users[0].projects[0].title, "Demo App")
        self.assertEqual(loaded_users[0].projects[0].tasks[0].title, "Setup repo")


if __name__ == "__main__":
    unittest.main()