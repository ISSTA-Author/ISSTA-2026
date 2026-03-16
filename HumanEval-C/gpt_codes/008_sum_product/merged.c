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

int sum_all(int *nums, int size) {
    int total = 0;
    for (int i = 0; i < size; i++) total += nums[i];
    return total;
}

int product_all(int *nums, int size) {
    int result = 1;
    for (int i = 0; i < size; i++) result *= nums[i];
    return result;
}

int total_sum(int *v, int n) {
    int s = 0;
    for (int i = 0; i < n; i++) s += v[i];
    return s;
}

int total_product(int *v, int n) {
    int p = 1;
    for (int i = 0; i < n; i++) p *= v[i];
    return p;
}

int accumulate(int *arr, int n) {
    int s = 0;
    int i = 0;
    while (i < n) { s += arr[i]; i++; }
    return s;
}

int multiply_all(int *arr, int n) {
    int p = 1;
    int i = 0;
    while (i < n) { p *= arr[i]; i++; }
    return p;
}

int add_elements(int *nums, int sz) {
    int total = 0;
    for (int k = 0; k < sz; k++) total += nums[k];
    return total;
}

int product_elements(int *nums, int sz) {
    int prod = 1;
    for (int k = 0; k < sz; k++) prod *= nums[k];
    return prod;
}
