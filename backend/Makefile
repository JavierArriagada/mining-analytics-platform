install:
	pip install -r requirements.txt
	pip install -r requirements-dev.txt

test:
	PYTHONPATH=. pytest

lint:
	flake8 app
	black --check app

format:
	black app

run:
	flask run
