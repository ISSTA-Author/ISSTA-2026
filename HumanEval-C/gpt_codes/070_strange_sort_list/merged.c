#include <ctype.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void strange_sort_list(int* lst, int n, int* result) {
    int sorted[n];
    for (int i = 0; i < n; i++) sorted[i] = lst[i];
    for (int i = 0; i < n - 1; i++) {
        for (int j = 0; j < n - i - 1; j++) {
            if (sorted[j] > sorted[j + 1]) {
                int temp = sorted[j];
                sorted[j] = sorted[j + 1];
                sorted[j + 1] = temp;
            }
        }
    }
    int left = 0, right = n - 1;
    for (int i = 0; i < n; i++) {
        if (i % 2 == 0) {
            result[i] = sorted[left++];
        } else {
            result[i] = sorted[right--];
        }
    }
}

void run(void) {

    int n;
    scanf("%d", &n);
    int lst[n], result[n];
    for (int i = 0; i < n; i++) scanf("%d", &lst[i]);
    strange_sort_list(lst, n, result);
    for (int i = 0; i < n; i++) {
        if (i > 0) printf(" ");
        printf("%d", result[i]);
    }
    printf("\n");
}

int main() {
    run();
    return 0;
}

void strange_sort_list(int* lst, int n, int* result) {
    int sorted[n];
    for (int i = 0; i < n; i++) sorted[i] = lst[i];
    for (int i = 0; i < n - 1; i++) {
        for (int j = 0; j < n - i - 1; j++) {
            if (sorted[j] > sorted[j + 1]) {
                int temp = sorted[j];
                sorted[j] = sorted[j + 1];
                sorted[j + 1] = temp;
            }
        }
    }
    int left = 0, right = n - 1;
    for (int i = 0; i < n; i++) {
        if (i % 2 == 0) {
            result[i] = sorted[left++];
        } else {
            result[i] = sorted[right--];
        }
    }
}

void strange_sort_list(int* lst, int n, int* result) {
    int sorted[n];
    for (int i = 0; i < n; i++) sorted[i] = lst[i];
    for (int i = 0; i < n - 1; i++) {
        for (int j = 0; j < n - i - 1; j++) {
            if (sorted[j] > sorted[j + 1]) {
                int temp = sorted[j];
                sorted[j] = sorted[j + 1];
                sorted[j + 1] = temp;
            }
        }
    }
    int left = 0, right = n - 1;
    for (int i = 0; i < n; i++) {
        if (i % 2 == 0) {
            result[i] = sorted[left++];
        } else {
            result[i] = sorted[right--];
        }
    }
}

void strange_sort_list(int* lst, int n, int* result) {
    int sorted[n];
    for (int i = 0; i < n; i++) sorted[i] = lst[i];
    for (int i = 0; i < n - 1; i++) {
        for (int j = 0; j < n - i - 1; j++) {
            if (sorted[j] > sorted[j + 1]) {
                int temp = sorted[j];
                sorted[j] = sorted[j + 1];
                sorted[j + 1] = temp;
            }
        }
    }
    int left = 0, right = n - 1;
    for (int i = 0; i < n; i++) {
        if (i % 2 == 0) {
            result[i] = sorted[left++];
        } else {
            result[i] = sorted[right--];
        }
    }
}

void strange_sort_list(int* lst, int n, int* result) {
    int sorted[n];
    for (int i = 0; i < n; i++) sorted[i] = lst[i];
    for (int i = 0; i < n - 1; i++) {
        for (int j = 0; j < n - i - 1; j++) {
            if (sorted[j] > sorted[j + 1]) {
                int temp = sorted[j];
                sorted[j] = sorted[j + 1];
                sorted[j + 1] = temp;
            }
        }
    }
    int left = 0, right = n - 1;
    for (int i = 0; i < n; i++) {
        if (i % 2 == 0) {
            result[i] = sorted[left++];
        } else {
            result[i] = sorted[right--];
        }
    }
}
