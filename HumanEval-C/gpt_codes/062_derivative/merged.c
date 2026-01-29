#include <ctype.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void derivative(int* xs, int n, int* result, int* result_n) {
    *result_n = (n > 0) ? n - 1 : 0;
    for (int i = 1; i < n; i++) {
        result[i - 1] = i * xs[i];
    }
}

void run(void) {

    int n;
    scanf("%d", &n);
    if (n == 0) {
        printf("\n");
        return 0;
    }
    int xs[n];
    for (int i = 0; i < n; i++) scanf("%d", &xs[i]);
    int result[n], result_n;
    derivative(xs, n, result, &result_n);
    if (result_n == 0) {
        printf("\n");
    } else {
        for (int i = 0; i < result_n; i++) {
            if (i > 0) printf(" ");
            printf("%d", result[i]);
        }
        printf("\n");
    }
}

int main() {
    run();
    return 0;
}

void derivative(int* xs, int n, int* result, int* result_n) {
    *result_n = (n > 0) ? n - 1 : 0;
    for (int i = 1; i < n; i++) {
        result[i - 1] = i * xs[i];
    }
}

void derivative(int* xs, int n, int* result, int* result_n) {
    *result_n = (n > 0) ? n - 1 : 0;
    for (int i = 1; i < n; i++) {
        result[i - 1] = i * xs[i];
    }
}

void derivative(int* xs, int n, int* result, int* result_n) {
    *result_n = (n > 0) ? n - 1 : 0;
    for (int i = 1; i < n; i++) {
        result[i - 1] = i * xs[i];
    }
}

void derivative(int* xs, int n, int* result, int* result_n) {
    *result_n = (n > 0) ? n - 1 : 0;
    for (int i = 1; i < n; i++) {
        result[i - 1] = i * xs[i];
    }
}
