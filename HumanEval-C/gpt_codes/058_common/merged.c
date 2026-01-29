#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

void common(int* arr1, int n1, int* arr2, int n2, int* result, int* count) {
    *count = 0;
    for (int i = 0; i < n1; i++) {
        for (int j = 0; j < n2; j++) {
            if (arr1[i] == arr2[j]) {
                int found = 0;
                for (int k = 0; k < *count; k++) {
                    if (result[k] == arr1[i]) {
                        found = 1;
                        break;
                    }
                }
                if (!found) result[(*count)++] = arr1[i];
                break;
            }
        }
    }
    for (int i = 0; i < *count - 1; i++) {
        for (int j = 0; j < *count - i - 1; j++) {
            if (result[j] > result[j + 1]) {
                int temp = result[j];
                result[j] = result[j + 1];
                result[j + 1] = temp;
            }
        }
    }
}

int main() {
    int n1, n2;
    scanf("%d", &n1);
    int arr1[n1];
    for (int i = 0; i < n1; i++) scanf("%d", &arr1[i]);
    scanf("%d", &n2);
    int arr2[n2];
    for (int i = 0; i < n2; i++) scanf("%d", &arr2[i]);
    int result[100];
    int count;
    common(arr1, n1, arr2, n2, result, &count);
    for (int i = 0; i < count; i++) {
        if (i > 0) printf(" ");
        printf("%d", result[i]);
    }
    printf("\n");
    return 0;
}

