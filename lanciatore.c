
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/types.h>
#include <sys/wait.h>

int main() {

    pid_t pid = fork();

    if (pid < 0) {
        perror("Errore fork");
        return 1;
    }

    if (pid == 0) {

        // Processo figlio
        execl("./somma", "somma", "15", "27", (char *)NULL);

        // Se execl fallisce
        perror("Errore execl");
        exit(1);

    } else {

        // Processo padre
        wait(NULL);

        printf("Calcolo completato\n");
    }

    return 0;
}
