#include <stdio.h>

void intersperse(int *arr, int n, int delim) {
    for (int i = 0; i < n; i++) {
        printf("%d", arr[i]);
        if (i < n - 1) printf(" %d", delim);
    }
    printf("\n");
}

int main(void) {
    int n, delim;
    scanf("%d %d", &n, &delim);
    int arr[n];
    for (int i = 0; i < n; i++) scanf("%d", &arr[i]);
    intersperse(arr, n, delim);
    return 0;
}

void print_interspersed(int *nums, int count, int separator) {
    for (int i = 0; i < count; i++) {
        printf("%d", nums[i]);
        if (i < count - 1) printf(" %d", separator);
    }
    printf("\n");
}

void insert_between(int *arr, int n, int sep) {
    for (int i = 0; i < n; i++) {
        printf("%d", arr[i]);
        if (i < n - 1) printf(" %d", sep);
    }
    printf("\n");
}

void weave_delimiter(int *vals, int len, int delim) {
    int i = 0;
    while (i < len) {
        printf("%d", vals[i]);
        if (i < len - 1) printf(" %d", delim);
        i++;
    }
    printf("\n");
}

void place_separator(int *nums, int cnt, int s) {
    for (int k = 0; k < cnt; k++) {
        if (k > 0) printf(" %d", s);
        printf("%d", nums[k]);
    }
    printf("\n");
}
