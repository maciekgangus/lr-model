"""Metric-learning losses and sampler (CPU, no pretrained weights)."""

import pytest

torch = pytest.importorskip("torch")

from lr_model.models.metric import arcface_logits, cross_source_supcon  # noqa: E402
from lr_model.train.train_metric import LangSourceBatchSampler  # noqa: E402


def test_arcface_margin_only_lowers_target():
    cos = torch.tensor([[0.9, 0.1], [0.2, 0.8]])
    y = torch.tensor([0, 1])
    out = arcface_logits(cos, y, margin=0.2, scale=1.0)
    assert out[0, 0] < 0.9 and out[1, 1] < 0.8
    assert torch.isclose(out[0, 1], torch.tensor(0.1))
    assert torch.isclose(out[1, 0], torch.tensor(0.2))


def test_supcon_prefers_cross_source_positives():
    import torch.nn.functional as F

    y = torch.tensor([0, 0, 0, 1])
    src = torch.tensor([0, 0, 1, 2])
    # anchor 0 is close to same-source 1, far from cross-source 2
    z = F.normalize(torch.tensor([[1.0, 0.0], [1.0, 0.05], [0.0, 1.0], [-1.0, 0.0]]), dim=1)
    loss_bad = cross_source_supcon(z, y, src)
    z2 = F.normalize(torch.tensor([[1.0, 0.0], [0.0, 1.0], [1.0, 0.05], [-1.0, 0.0]]), dim=1)
    loss_good = cross_source_supcon(z2, y, src)
    assert loss_good < loss_bad


def test_sampler_spreads_sources():
    rows = [{"language": "a", "source": "s1"}] * 50 + [{"language": "a", "source": "s2"}] * 5
    rows += [{"language": "b", "source": "s3"}] * 20
    s = LangSourceBatchSampler(rows, {"a": 0, "b": 1}, p_langs=2, k=4, steps=3, seed=0)
    for batch in s:
        assert len(batch) == 8
        a_src = {rows[i]["source"] for i in batch if rows[i]["language"] == "a"}
        assert a_src == {"s1", "s2"}
