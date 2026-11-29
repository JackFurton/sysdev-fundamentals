# Mini shell

Build a shell in C, one stage at a time. `make minishell` from the repo root
builds it; run `./os-internals/labs/minishell/minishell`.

Stages, each one working before the next:

- [ ] **1. REPL.** Print a prompt, read a line, exit on `exit` or EOF (Ctrl-D).
- [ ] **2. Run a command.** Split the line on whitespace, `fork`, `execvp` in
      the child, `waitpid` in the parent. Print an error if exec fails.
- [ ] **3. Builtins.** `cd` and `exit`. Why can't `cd` be an external program?
- [ ] **4. Exit status.** Store the last exit code; support `echo $?`.
- [ ] **5. Redirection.** `>`, `>>`, `<` using `open` and `dup2`.
- [ ] **6. One pipe.** `ls | wc -l` with `pipe`, two forks, and closing the
      right fds (forget one and `wc` hangs forever: find out why).
- [ ] **7. N pipes.** `cat f | grep x | sort | uniq -c`.
- [ ] **8. Background jobs.** Trailing `&`; reap finished children with a
      `SIGCHLD` handler so there are no zombies.
- [ ] **9. Signals.** Ctrl-C kills the foreground child, not the shell.

Questions to answer in `NOTES.md` here when done:

1. Why fork then exec instead of one "spawn" call?
2. What would break if the parent didn't close its copies of the pipe fds?
3. What's the difference between a zombie and an orphan, and which one did
   stage 8 fix?
