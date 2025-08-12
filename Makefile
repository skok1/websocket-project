.ONESHELL:
PROJECT_NAME=websocket_project
APP_NAME="websocket_app"

.PHONY: build
build:
	@docker-compose -f docker-compose.yaml -p $(PROJECT_NAME) build

.PHONY: run
run:
	@docker-compose -f docker-compose.yaml -p $(PROJECT_NAME) up -d

.PHONY: stop
stop:
	@docker-compose -f docker-compose.yaml -p $(PROJECT_NAME) down

.PHONY: docker-ps
docker-ps:
	@docker-compose -f docker-compose.yaml -p $(PROJECT_NAME) ps

.PHONY: run-log
run-log:
	@docker-compose -f docker-compose.yaml -p $(PROJECT_NAME) up

.PHONY: logs
logs:
	@docker-compose -f docker-compose.yaml -p $(PROJECT_NAME) logs -f $(APP_NAME)

.PHONY: shell
shell:
	@docker-compose -f docker-compose.yaml -p $(PROJECT_NAME) exec $(APP_NAME) sh

.PHONY: lock
lock:
	@poetry lock

