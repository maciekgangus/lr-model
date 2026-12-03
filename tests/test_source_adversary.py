"""Source adversary helpers in lr_model.train.train_metric."""

import pytest

torch = pytest.importorskip("torch")

from lr_model.train.train_metric import _GradReverse, same_language_source_mask  # noqa: E402


def test_same_language_source_mask():
    rows = [
        {"language": "en", "source": "a"},
        {"language": "en", "source": "b"},
        {"language": "fr", "source": "c"},
    ]
    m = same_language_source_mask(rows, {"en": 0, "fr": 1}, {"a": 0, "b": 1, "c": 2})
    assert m.tolist() == [[True, True, False], [False, False, True]]


def test_grad_reverse_flips_and_scales():
    x = torch.ones(3, requires_grad=True)
    _GradReverse.apply(x, 0.5).sum().backward()
    assert torch.allclose(x.grad, torch.full((3,), -0.5))
