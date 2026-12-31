.PHONY: help build lint test check run
PORT ?= 4173

help:
	@echo 'build/check - validate static site; lint/test - checks; run - localhost preview'

build: check

lint:
	python3 -B tools/check.py

test:
	python3 -B -m unittest discover -s tests -v

check: lint test

run:
	python3 -B -m http.server $(PORT) --bind 127.0.0.1 --directory public
