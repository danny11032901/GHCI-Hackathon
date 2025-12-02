run:
	uvicorn backend.app.main:app --reload

test:
	pytest -q

format:
	black backend

docker:
	docker-compose up --build
