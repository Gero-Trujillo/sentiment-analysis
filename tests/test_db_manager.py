import unittest
from src.database.db_manager import DbManager

class TestDbManager(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.db_manager = DbManager('data/comments.db')

    def test_connection(self):
        self.assertIsNotNone(self.db_manager.connection)

    def test_retrieve_comments(self):
        comments = self.db_manager.retrieve_comments()
        self.assertIsInstance(comments, list)
        self.assertGreater(len(comments), 0)

    def test_save_results(self):
        sample_results = [
            {'comment': 'Great product!', 'sentiment': 'Positive'},
            {'comment': 'Not what I expected.', 'sentiment': 'Negative'}
        ]
        self.db_manager.save_results(sample_results)
        # Assuming we can retrieve results to verify
        saved_results = self.db_manager.retrieve_results()
        self.assertEqual(len(saved_results), len(sample_results))

if __name__ == '__main__':
    unittest.main()