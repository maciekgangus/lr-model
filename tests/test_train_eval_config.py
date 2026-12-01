"""Superficial tests: config plumbing + lazy-import guards (no torch needed)."""

import pytest

from lr_model.train.train import TrainConfig


def test_train_config_from_yaml(tmp_path):
    p = tmp_path / "c.yaml"
    p.write_text(
        "seed: 1\nrun_name: t\ndata: {splits_dir: data/processed/splits, image_size: 256}\n"
        "model: {name: baseline_cnn, num_classes: 30}\ntrain: {epochs: 2, batch_size: 8}\n",
        encoding="utf-8",
    )
    cfg = TrainConfig.from_yaml(p, run_name="override")
    assert cfg.run_name == "override"
    assert cfg.data["image_size"] == 256
    assert cfg.train["epochs"] == 2
    assert cfg.model["num_classes"] == 30


def test_train_config_defaults():
    cfg = TrainConfig()
    assert cfg.model["name"] == "baseline_cnn"
    assert cfg.train["loss"] == "focal"


def test_models_importable_without_torch():
    # modules must import without the ml extra; classes raise only on use
    import importlib

    for mod in ("baseline_cnn", "paddle_backbone", "build"):
        importlib.import_module(f"lr_model.models.{mod}")
    from lr_model.models import build

    assert build.ALL_MODELS
    assert build.is_paddle_model("paddle_backbone")
    assert not build.is_paddle_model("baseline_cnn")
    with pytest.raises((ImportError, ValueError)):
        build.build_model({"name": "paddle_backbone"})
    with pytest.raises(ValueError):
        build.build_model({"name": "nope"})


def test_partial_yaml_keeps_new_default_keys(tmp_path):
    p = tmp_path / "c.yaml"
    p.write_text("train: {epochs: 3}\n", encoding="utf-8")
    cfg = TrainConfig.from_yaml(p)
    assert cfg.train["epochs"] == 3
    assert cfg.train["sampler"] == "sqrt_inv"  # default survives a partial section


def test_class_balanced_weights_upweight_rare_classes():
    from lr_model.train.train import class_balanced_weights

    w = class_balanced_weights([0] * 100 + [1] * 4)
    assert w[-1] > w[0]
    assert abs(sum(w[:100]) / sum(w[100:]) - 5.0) < 1e-6  # sqrt(100/4)


def test_dataset_label_map():
    from lr_model.data.dataset import label_map

    m = label_map(["en", "pl"])
    assert m == {"en": 0, "pl": 1}


def test_eval_metrics_pure():
    from lr_model.eval.evaluate import compute_metrics

    langs = {"en": 0, "pl": 1}
    m = compute_metrics([0, 0, 1, 1], [0, 1, 1, 1], langs, top3_ok=3, total=4)
    assert m["n"] == 4
    assert m["top3_acc"] == 0.75
    assert 0 < m["macro_f1"] < 1
    assert set(m["per_language"]) == {"en", "pl"}
