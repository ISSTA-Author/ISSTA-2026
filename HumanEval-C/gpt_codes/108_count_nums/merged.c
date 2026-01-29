#include <ctype.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int digit_sum(int n) {
    if (n == 0) return 0;
    if (n > 0) {
        int sum = 0;
        while (n > 0) {
            sum += n % 10;
            n /= 10;
        }
        return sum;
    } else {
        n = -n;
        int sum = 0;
        while (n > 0) {
            sum += n % 10;
            n /= 10;
        }
        return -sum + 2 * (sum % 10);
    }
}

int count_nums(int n, int arr[]) {
    int count = 0;
    for (int i = 0; i < n; i++) {
        if (digit_sum(arr[i]) > 0) {
            count++;
        }
    }
    return count;
}

void run(void) {

    int n;
    scanf("%d", &n);
    int arr[n];
    for (int i = 0; i < n; i++) {
        scanf("%d", &arr[i]);
    }
    printf("%d\n", count_nums(n, arr));
}

int main() {
    run();
    return 0;
}
