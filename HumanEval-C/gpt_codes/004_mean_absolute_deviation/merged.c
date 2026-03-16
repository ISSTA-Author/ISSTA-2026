#include <math.h>
#include <stdio.h>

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

void run(void) {

    int n;
    scanf("%d", &n);
    double arr[n];
    for (int i = 0; i < n; i++) scanf("%lf", &arr[i]);
    double mean = calculate_mean(arr, n);
    double mad = calculate_mad(arr, n, mean);
    printf("%f\n", mad);
}

int main() {
    run();
    return 0;
}

double mean(double *data, int size) {
    double total = 0;
    for (int i = 0; i < size; i++) total += data[i];
    return total / size;
}

double mad(double *data, int size, double avg) {
    double total = 0;
    for (int i = 0; i < size; i++) total += fabs(data[i] - avg);
    return total / size;
}

double avg(double *v, int n) {
    double s = 0;
    for (int i = 0; i < n; i++) s += v[i];
    return s / n;
}

double abs_dev(double *v, int n, double m) {
    double s = 0;
    for (int i = 0; i < n; i++) s += fabs(v[i] - m);
    return s / n;
}

double compute_average(double *nums, int cnt) {
    double tot = 0;
    int k = 0;
    while (k < cnt) { tot += nums[k]; k++; }
    return tot / cnt;
}

double compute_deviation(double *nums, int cnt, double av) {
    double tot = 0;
    for (int k = 0; k < cnt; k++) tot += fabs(nums[k] - av);
    return tot / cnt;
}

double get_mean(double *arr, int sz) {
    double total = 0.0;
    for (int i = 0; i < sz; i++) total += arr[i];
    return total / sz;
}

double get_mad(double *arr, int sz, double mu) {
    double total = 0.0;
    for (int i = 0; i < sz; i++) total += fabs(arr[i] - mu);
    return total / sz;
}
