SHELL := /bin/bash
PYTHON_BIN ?= python3.11
VENV := .venv
PYTHON := $(VENV)/bin/python
PIP := $(VENV)/bin/pip
RUFF := $(VENV)/bin/ruff
MYPY := $(VENV)/bin/mypy
PYTEST := $(VENV)/bin/pytest
PACKAGE_NAME := gaic
PACKAGE_VERSION := 0.1.0
PACKAGE_FILE := dist/$(PACKAGE_NAME)-$(PACKAGE_VERSION).tar.gz

.PHONY: install lint test run package clean

install:
	$(PYTHON_BIN) -m venv --clear $(VENV)
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements-dev.lock
	$(PIP) install -e .
	@if [ ! -f .env ]; then cp .env.example .env; fi

lint:
	$(RUFF) check .
	$(MYPY) app tests

test:
	$(PYTEST)

run:
	$(PYTHON) -m app.main

package:
	mkdir -p dist
	tar \
		--exclude='./.git' \
		--exclude='./.venv' \
		--exclude='./dist' \
		--exclude='./__pycache__' \
		--exclude='./.pytest_cache' \
		--exclude='./.mypy_cache' \
		--exclude='./.ruff_cache' \
		-czf $(PACKAGE_FILE) .

clean:
	rm -rf dist
