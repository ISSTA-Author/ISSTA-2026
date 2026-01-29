#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

void incr_list(int* arr, int n, int* result) {
    for (int i = 0; i < n; i++) {
        result[i] = arr[i] + 1;
    }
}

int main() {
    int n;
    scanf("%d", &n);
    if (n == 0) {
        printf("\n");
        return 0;
    }
    int arr[n], result[n];
    for (int i = 0; i < n; i++) scanf("%d", &arr[i]);
    incr_list(arr, n, result);
    for (int i = 0; i < n; i++) {
        if (i > 0) printf(" ");
        printf("%d", result[i]);
    }
    printf("\n");
    return 0;
}

