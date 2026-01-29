#include <stdio.h>
#include <math.h>

double calculate_mean(double *arr, int n) {
    double sum = 0;
    for (int i = 0; i < n; i++) sum += arr[i];
    return sum / n;
}

double calculate_mad(double *arr, int n, double mean) {
    double sum = 0;
    for (int i = 0; i < n; i++) sum += fabs(arr[i] - mean);
    return sum / n;
}

int main(void) {
    int n;
    scanf("%d", &n);
    double arr[n];
    for (int i = 0; i < n; i++) scanf("%lf", &arr[i]);
    double mean = calculate_mean(arr, n);
    double mad = calculate_mad(arr, n, mean);
    printf("%f\n", mad);
    return 0;
}
