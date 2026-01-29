#include <ctype.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int is_prime(int n) {
    if (n < 2) return 0;
    if (n == 2) return 1;
    if (n % 2 == 0) return 0;
    for (int i = 3; i * i <= n; i += 2) {
        if (n % i == 0) return 0;
    }
    return 1;
}

void count_up_to(int n, int *result, int *size) {
    *size = 0;
    for (int i = 2; i < n; i++) {
        if (is_prime(i)) {
            result[(*size)++] = i;
        }
    }
}

void run(void) {

    int n;
    scanf("%d", &n);
    int result[10000], size;
    count_up_to(n, result, &size);
    for (int i = 0; i < size; i++) {
        printf("%d", result[i]);
        if (i < size - 1) printf(" ");
    }
    printf("\n");
}

int main() {
    run();
    return 0;
}
