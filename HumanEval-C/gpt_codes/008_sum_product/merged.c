#include <stdio.h>

int compute_sum(int *arr, int n) {
    int sum = 0;
    for (int i = 0; i < n; i++) sum += arr[i];
    return sum;
}

int compute_product(int *arr, int n) {
    int prod = 1;
    for (int i = 0; i < n; i++) prod *= arr[i];
    return prod;
}

int main(void) {
    int n;
    scanf("%d", &n);
    int arr[n];
    for (int i = 0; i < n; i++) scanf("%d", &arr[i]);
    int sum = compute_sum(arr, n);
    int prod = compute_product(arr, n);
    printf("%d %d\n", sum, prod);
    return 0;
}
