import unittest
from src.models.classifier import Classifier

class TestClassifier(unittest.TestCase):

    def setUp(self):
        self.classifier = Classifier()
        self.classifier.train_model()  # Assuming there's a method to train the model

    def test_positive_classification(self):
        comment = "I love this product! It's amazing."
        result = self.classifier.predict(comment)
        self.assertEqual(result, "Positive")

    def test_negative_classification(self):
        comment = "This is the worst experience I've ever had."
        result = self.classifier.predict(comment)
        self.assertEqual(result, "Negative")

    def test_empty_comment(self):
        comment = ""
        result = self.classifier.predict(comment)
        self.assertIsNone(result)  # Assuming the model returns None for empty input

    def test_unseen_comment(self):
        comment = "This is an average product."
        result = self.classifier.predict(comment)
        self.assertIn(result, ["Positive", "Negative"])  # Assuming it can classify unseen comments

if __name__ == '__main__':
    unittest.main()