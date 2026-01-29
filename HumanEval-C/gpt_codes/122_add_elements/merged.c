#include <ctype.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int add_elements(int n, int arr[], int k) {
    int sum = 0;
    for (int i = 0; i < k && i < n; i++) {
        if (arr[i] >= -99 && arr[i] <= 99) {
            sum += arr[i];
        }
    }
    return sum;
}

void run(void) {

    int test_cases;
    scanf("%d", &test_cases);
    
    char line[10000];
    scanf(" %[^\n]", line);
    
    int arr[1000], arr_size = 0;
    char *token = strtok(line, " ");
    while (token != NULL) {
        arr[arr_size++] = atoi(token);
        token = strtok(NULL, " ");
    }
    
    int k;
    scanf("%d", &k);
    
    int result = add_elements(arr_size, arr, k);
    printf("%d\n", result);
}

int main() {
    run();
    return 0;
}

int add_elements(int n, int arr[], int k) {
    int sum = 0;
    for (int i = 0; i < k && i < n; i++) {
        if (arr[i] >= -99 && arr[i] <= 99) {
            sum += arr[i];
        }
    }
    return sum;
}

int add_elements(int n, int arr[], int k) {
    int sum = 0;
    for (int i = 0; i < k && i < n; i++) {
        if (arr[i] >= -99 && arr[i] <= 99) {
            sum += arr[i];
        }
    }
    return sum;
}

int add_elements(int n, int arr[], int k) {
    int sum = 0;
    for (int i = 0; i < k && i < n; i++) {
        if (arr[i] >= -99 && arr[i] <= 99) {
            sum += arr[i];
        }
    }
    return sum;
}

int add_elements(int n, int arr[], int k) {
    int sum = 0;
    for (int i = 0; i < k && i < n; i++) {
        if (arr[i] >= -99 && arr[i] <= 99) {
            sum += arr[i];
        }
    }
    return sum;
}
