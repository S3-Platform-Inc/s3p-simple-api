# Makefile for Python FastAPI project with uv environment on Unix/macOS

VENV_DIR := .venv
ENV_TEMPLATE := .env.template
ENV_FILE := .env

.PHONY: init-env create-env clean

# Initialize virtual environment and install dependencies with uv (Unix/macOS compatible)
init-env:
	@echo "Initializing virtual environment and installing dependencies..."
	uv venv $(VENV_DIR)
	uv sync --locked

# Create .env from template if it doesn't exist (Unix/macOS shell compatible)
create-env:
	@if [ ! -f $(ENV_FILE) ]; then \
		echo "Creating $(ENV_FILE) from template..."; \
		cp $(ENV_TEMPLATE) $(ENV_FILE); \
	else \
		echo "$(ENV_FILE) already exists, skipping."; \
	fi

# Clean virtual env and Python cache files safely in Unix/macOS
clean:
	@echo "Cleaning project directory..."
	rm -rf $(VENV_DIR)
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -name '*.pyc' -delete
