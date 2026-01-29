#include <ctype.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void make_a_pile(int n, int *result) {
    for (int i = 0; i < n; i++) {
        result[i] = n + 2 * i;
    }
}

void run(void) {

    int n;
    scanf("%d", &n);
    int result[n];
    make_a_pile(n, result);
    for (int i = 0; i < n; i++) {
        printf("%d", result[i]);
        if (i < n - 1) printf(" ");
    }
    printf("\n");
}

int main() {
    run();
    return 0;
}
