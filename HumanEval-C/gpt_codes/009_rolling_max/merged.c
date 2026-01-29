#include <stdio.h>

void rolling_max(int *arr, int n) {
    int max_val = arr[0];
    for (int i = 0; i < n; i++) {
        if (arr[i] > max_val) max_val = arr[i];
        printf("%d", max_val);
        if (i < n - 1) printf(" ");
    }
    printf("\n");
}

int main(void) {
    int n;
    scanf("%d", &n);
    int arr[n];
    for (int i = 0; i < n; i++) scanf("%d", &arr[i]);
    rolling_max(arr, n);
    return 0;
}
