import unittest
import os
import tempfile
from unittest.mock import patch

import storage


class TestStorage(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.data_file = os.path.join(self.temp_dir.name, "tasks.csv")
        self.patch_file = patch.object(storage, "DATA_FILE", self.data_file)
        self.patch_file.start()

    def tearDown(self):
        self.patch_file.stop()
        self.temp_dir.cleanup()

    def test_initialize_storage(self):
        storage.initialize_storage()
        self.assertTrue(os.path.exists(self.data_file))

    def test_load_empty_tasks(self):
        storage.initialize_storage()
        self.assertEqual(storage.load_tasks(), [])

    def test_save_and_load_task(self):
        task = {
            "task_id": "1",
            "title": "Test Task",
            "category": "Study",
            "priority": "High",
            "deadline": "2026-12-05",
            "status": "Pending",
            "created_date": "2026-12-03"
        }

        storage.save_tasks([task])
        loaded_tasks = storage.load_tasks()

        self.assertEqual(len(loaded_tasks), 1)
        self.assertEqual(loaded_tasks[0]["title"], "Test Task")


if __name__ == "__main__":
    unittest.main()
