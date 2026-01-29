#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <ctype.h>

int compare_asc(const void *a, const void *b) {
    return *(int*)a - *(int*)b;
}

int compare_desc(const void *a, const void *b) {
    return *(int*)b - *(int*)a;
}

void sort_array(int n, int arr[]) {
    if (n == 0) return;
    int sum = arr[0] + arr[n-1];
    if (sum % 2 == 1) {
        qsort(arr, n, sizeof(int), compare_asc);
    } else {
        qsort(arr, n, sizeof(int), compare_desc);
    }
}

int main() {
    int n;
    scanf("%d", &n);
    if (n == 0) {
        printf("\n");
        return 0;
    }
    int arr[n];
    for (int i = 0; i < n; i++) {
        scanf("%d", &arr[i]);
    }
    sort_array(n, arr);
    for (int i = 0; i < n; i++) {
        printf("%d", arr[i]);
        if (i < n - 1) printf(" ");
    }
    printf("\n");
    return 0;
}

