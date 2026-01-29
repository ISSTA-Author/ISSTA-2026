#include <ctype.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void to_binary(int n, char *result) {
    if (n == 0) {
        strcpy(result, "0");
        return;
    }
    char temp[100];
    int idx = 0;
    while (n > 0) {
        temp[idx++] = (n % 2) + '0';
        n /= 2;
    }
    for (int i = 0; i < idx; i++) {
        result[i] = temp[idx - 1 - i];
    }
    result[idx] = 0;
}

void rounded_avg(int n, int m, char *result) {
    if (n > m) {
        strcpy(result, "-1");
        return;
    }
    int sum = 0;
    for (int i = n; i <= m; i++) {
        sum += i;
    }
    int avg = (sum + (m - n + 1) / 2) / (m - n + 1);
    to_binary(avg, result);
}

void run(void) {

    int n, m;
    scanf("%d %d", &n, &m);
    char result[100];
    rounded_avg(n, m, result);
    printf("%s\n", result);
}

int main() {
    run();
    return 0;
}
