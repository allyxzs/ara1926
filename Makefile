.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1926 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1926 demo
grafico:
	./bin/ara1926 grafico assets/grafico.svg
serve:
	./bin/ara1926 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1926 grafico /tmp/ara1926-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1926-grafico-check.svg
	./bin/ara1926 demo > /dev/null
	./bin/ara1926 balance exemplo/margarita.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
