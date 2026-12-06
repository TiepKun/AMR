.PHONY: help test fmt clean
help:
	@echo "make test   - chay pytest"
	@echo "make clean  - xoa cache python"
test:
	pytest -q
clean:
	find . -name __pycache__ -type d -exec rm -rf {} + 2>/dev/null || true
