#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

int monotonic(int* arr, int n) {
    if (n <= 1) return 1;
    int increasing = 1, decreasing = 1;
    for (int i = 1; i < n; i++) {
        if (arr[i] > arr[i-1]) decreasing = 0;
        if (arr[i] < arr[i-1]) increasing = 0;
    }
    return increasing || decreasing;
}

int main() {
    int n;
    scanf("%d", &n);
    int arr[n];
    for (int i = 0; i < n; i++) scanf("%d", &arr[i]);
    printf("%s\n", monotonic(arr, n) ? "True" : "False");
    return 0;
}

