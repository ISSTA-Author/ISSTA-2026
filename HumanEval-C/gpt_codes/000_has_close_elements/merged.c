#include <math.h>
#include <stdio.h>

int has_close_elements(double *arr, int n, double threshold) {
    for (int i = 0; i < n; i++) {
        for (int j = i + 1; j < n; j++) {
            if (fabs(arr[i] - arr[j]) < threshold) {
                return 1;
            }
        }
    }
    return 0;
}

int main(void) {
    int n;
    double threshold;
    scanf("%d %lf", &n, &threshold);
    double arr[n];
    for (int i = 0; i < n; i++) scanf("%lf", &arr[i]);
    if (has_close_elements(arr, n, threshold)) {
        printf("True\n");
    } else {
        printf("False\n");
    }
    return 0;
}

int check_close(double *numbers, int size, double thresh) {
    for (int i = 0; i < size; i++) {
        for (int j = i + 1; j < size; j++) {
            if (fabs(numbers[i] - numbers[j]) < thresh) {
                return 1;
            }
        }
    }
    return 0;
}

int elements_within_range(double *vals, int sz, double thr) {
    for (int p = 0; p < sz; p++) {
        for (int q = p + 1; q < sz; q++) {
            double d = vals[p] - vals[q];
            if (d < 0) d = -d;
            if (d < thr) return 1;
        }
    }
    return 0;
}

int nearby_pair_exists(double *seq, int len, double limit) {
    int i = 0;
    while (i < len) {
        int j = i + 1;
        while (j < len) {
            if (fabs(seq[i] - seq[j]) < limit) return 1;
            j++;
        }
        i++;
    }
    return 0;
}

int close_enough(double *items, int n, double eps) {
    for (int a = 0; a < n - 1; a++) {
        for (int b = a + 1; b < n; b++) {
            if (fabs(items[a] - items[b]) < eps) return 1;
        }
    }
    return 0;
}
