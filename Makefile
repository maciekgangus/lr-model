.PHONY: setup setup-ml lint format test clean data splits augment train train-paddle eval serve

setup:
	uv sync --extra dev

setup-ml:
	uv sync --extra dev --extra ml --extra serve

lint:
	uv run ruff check download.py scripts src tests
	uv run ruff format --check download.py scripts src tests

format:
	uv run ruff format download.py scripts src tests
	uv run ruff check --fix download.py scripts src tests

test:
	uv run pytest -q

data:
	uv run python -m lr_model.data.build_manifest

splits:
	uv run python -m lr_model.data.splits

augment:
	uv run python scripts/run_augmentation.py

train:
	uv run python -m lr_model.train.train --config configs/example.yaml

train-paddle:
	uv run python -m lr_model.train.train_paddle --config configs/paddle.yaml

eval:
	uv run python -m lr_model.eval.evaluate

serve:
	uv run uvicorn lr_model.api.app:app --reload

clean:
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
	rm -rf .pytest_cache .ruff_cache .mypy_cache dist build *.egg-info
