
#include <stdio.h>
#include <stdlib.h>

int main(int argc, char *argv[]) {

    if (argc != 3) {
        printf("Errore: inserire due numeri\n");
        return 1;
    }

    int n1 = atoi(argv[1]);
    int n2 = atoi(argv[2]);

    int somma = n1 + n2;

    printf("La somma è: %d\n", somma);

    return 0;
}
