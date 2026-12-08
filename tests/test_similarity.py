
import unittest

from app.services.vector_store import cosine_similarity


class TestCosineSimilarity(unittest.TestCase):

    def test_identical_vectors(self):

        result = cosine_similarity(
            [1, 2, 3],
            [1, 2, 3]
        )

        self.assertAlmostEqual(result, 1.0)


    def test_orthogonal_vectors(self):

        result = cosine_similarity(
            [1, 0],
            [0, 1]
        )

        self.assertAlmostEqual(result, 0.0)


    def test_opposite_vectors(self):

        result = cosine_similarity(
            [1, 0],
            [-1, 0]
        )

        self.assertAlmostEqual(result, -1.0)


    def test_zero_vector(self):

        result = cosine_similarity(
            [0, 0],
            [1, 2]
        )

        self.assertEqual(result, 0.0)


    def test_dimension_mismatch(self):

        with self.assertRaises(ValueError):

            cosine_similarity(
                [1, 2],
                [1, 2, 3]
            )


    def test_invalid_vector(self):

        with self.assertRaises(ValueError):

            cosine_similarity(
                [float("nan"), 1],
                [1, 2]
            )


if __name__ == "__main__":
    unittest.main()
