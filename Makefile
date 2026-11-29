PY ?= python3
CC ?= cc
CFLAGS ?= -Wall -Wextra -g

.PHONY: test test-dsa test-programming new log minishell clean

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

clean:
	rm -f os-internals/labs/minishell/minishell linux/labs/access.log
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
