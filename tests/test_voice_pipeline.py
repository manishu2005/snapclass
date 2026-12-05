import numpy as np
import pytest

from src.pipelines.voice_utils import (
    normalize_embedding,
    identify_speaker,
)
class TestNormalizeEmbedding:
    def test_normalizes_vector(self):
        result = normalize_embedding([3.0, 4.0])

        np.testing.assert_allclose(result, [0.6, 0.8])

    def test_return_zero_vector_unchanged(self):
        result = normalize_embedding([0.0, 0.0])
        np.testing.assert_array_equal(result, [0.0, 0.0])

    def test_flattens_embedding(self):
        result = normalize_embedding([[3.0, 4.0]])
        assert result.shape == (2,)
        np.testing.assert_allclose(result, [0.6, 0.8])

    def test_return_float32(self):
        result = normalize_embedding([3,4])
        assert result.dtype == np.float32

class TestIdentifySpeaker:
    def test_identifies_matching_speaker(self):
        candidates = {
            "student_1": [1.0, 0.0],
            "student_2": [0.0, 1.0],
        }

        sid, score = identify_speaker(
            [0.99, 0.01],
            candidates,
            threshold=0.65,
        )

        assert sid == "student_1"
        assert score >= 0.65

    def test_returns_none_for_below_threshold(self):
        candidates = {
            "student_1": [1.0, 0.0],
        }

        sid, score = identify_speaker(
            [0.0, 1.0],
            candidates,
            threshold=0.65,
        )

        assert sid is None
        assert score < 0.65

    def test_returns_none_for_missing_embedding(self):
        sid, score = identify_speaker(None, {"student_1":[1.0, 0.0]})
        assert sid is None
        assert score == 0.0

    def test_returns_none_for_empty_candidates(self):
        sid, score = identify_speaker(None, {"student_1":[1.0, 0.0]})
        assert sid is None
        assert score == 0.0

    def test_skips_none_stored_embeddings(self):
        candidates = {
            "student_1":None,
            "student_2":[1.0, 0.0]
        }

        sid, score = identify_speaker(
            [1.0, 0.0],
            candidates
        )

        assert sid == "student_2"
        assert score == pytest.approx(1.0)
