#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

double median(int* arr, int n) {
    int sorted[n];
    for (int i = 0; i < n; i++) sorted[i] = arr[i];
    for (int i = 0; i < n - 1; i++) {
        for (int j = 0; j < n - i - 1; j++) {
            if (sorted[j] > sorted[j + 1]) {
                int temp = sorted[j];
                sorted[j] = sorted[j + 1];
                sorted[j + 1] = temp;
            }
        }
    }
    if (n % 2 == 0) {
        return (sorted[n/2 - 1] + sorted[n/2]) / 2.0;
    }
    return sorted[n/2];
}

int main() {
    int n;
    scanf("%d", &n);
    int arr[n];
    for (int i = 0; i < n; i++) scanf("%d", &arr[i]);
    double result = median(arr, n);
    if (result == (int)result) {
        printf("%d\n", (int)result);
    } else {
        printf("%.1f\n", result);
    }
    return 0;
}

