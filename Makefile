PY ?= python3
CC ?= cc
CFLAGS ?= -Wall -Wextra -g
CXX ?= c++
OPT ?= -O2

.PHONY: test test-dsa test-programming new log minishell perf clean

test:
	@$(PY) scripts/run_tests.py

test-dsa:
	@$(PY) scripts/run_tests.py dsa

test-programming:
	@$(PY) scripts/run_tests.py programming

new:
	@test -n "$(NAME)" || (echo "usage: make new NAME=group_anagrams PATTERN=hashing" && exit 1)
	@$(PY) scripts/new_problem.py $(NAME) $(or $(PATTERN),unsorted)

log:
	@$(PY) linux/labs/gen_access_log.py > linux/labs/access.log
	@echo "wrote linux/labs/access.log ($$(wc -l < linux/labs/access.log | tr -d ' ') lines)"

minishell: os-internals/labs/minishell/minishell

os-internals/labs/minishell/minishell: os-internals/labs/minishell/minishell.c
	$(CC) $(CFLAGS) -o $@ $<

perf:
	@test -n "$(LAB)" || (echo "usage: make perf LAB=01_traversal [OPT=-O3]" && exit 1)
	@mkdir -p computer-fundamentals/labs/bin
	$(CXX) -std=c++20 $(OPT) -Wall -Wextra -o computer-fundamentals/labs/bin/$(LAB) computer-fundamentals/labs/$(LAB).cpp -lpthread
	@./computer-fundamentals/labs/bin/$(LAB)

clean:
	rm -rf os-internals/labs/minishell/minishell linux/labs/access.log computer-fundamentals/labs/bin
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
