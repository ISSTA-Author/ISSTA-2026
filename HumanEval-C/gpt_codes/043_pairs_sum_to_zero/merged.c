#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

int pairs_sum_to_zero(int* arr, int n) {
    for (int i = 0; i < n - 1; i++) {
        for (int j = i + 1; j < n; j++) {
            if (arr[i] + arr[j] == 0) return 1;
        }
    }
    return 0;
}

int main() {
    int n;
    scanf("%d", &n);
    int arr[n];
    for (int i = 0; i < n; i++) scanf("%d", &arr[i]);
    printf("%s\n", pairs_sum_to_zero(arr, n) ? "True" : "False");
    return 0;
}

