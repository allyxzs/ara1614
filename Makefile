.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1614 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1614 demo
grafico:
	./bin/ara1614 grafico assets/grafico.svg
serve:
	./bin/ara1614 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1614 grafico /tmp/ara1614-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1614-grafico-check.svg
	./bin/ara1614 demo > /dev/null
	./bin/ara1614 calculate exemplo/input.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
