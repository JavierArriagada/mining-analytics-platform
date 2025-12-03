install:
	python3 -m pip install --upgrade pip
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
