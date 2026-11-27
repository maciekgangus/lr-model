.PHONY: setup setup-ml lint format test clean data train eval serve

setup:
	uv sync --extra dev

setup-ml:
	uv sync --extra dev --extra ml --extra serve

lint:
	uv run ruff check src tests
	uv run ruff format --check src tests

format:
	uv run ruff format src tests
	uv run ruff check --fix src tests

test:
	uv run pytest -q

data:
	uv run python -m lr_model.data.build_manifest

train:
	uv run python -m lr_model.train.train

eval:
	uv run python -m lr_model.eval.evaluate

serve:
	uv run uvicorn lr_model.api.app:app --reload

clean:
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
	rm -rf .pytest_cache .ruff_cache .mypy_cache dist build *.egg-info
