install:
	pip install -r requirements.txt
	pip install -r requirements-dev.txt

test:
	pytest

lint:
	flake8 app
	black --check app

format:
	black app

run:
	flask run
