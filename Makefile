.PHONY: install test build docker
install:
	pip install -r requirements.txt
test:
	pytest tests/ -v
docker:
	docker build -t ironclad .
