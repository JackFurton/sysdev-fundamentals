#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <sys/wait.h>

#define MAX_ARGS 64

int main(void) {
    char *line = NULL;
    size_t cap = 0;

    for (;;) {
        printf("msh> ");
        fflush(stdout);

        if (getline(&line, &cap, stdin) == -1) {
            putchar('\n');
            break;
        }
        line[strcspn(line, "\n")] = '\0';

        /* Stage 2 onwards: tokenize `line` into argv, fork, execvp, waitpid. */
        (void)MAX_ARGS;
        printf("you typed: %s\n", line);
    }

    free(line);
    return 0;
}
