#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

int will_it_fly(int* q, int n, int w) {
    int sum = 0;
    for (int i = 0; i < n; i++) sum += q[i];
    if (sum > w) return 0;
    for (int i = 0; i < n / 2; i++) {
        if (q[i] != q[n - 1 - i]) return 0;
    }
    return 1;
}

int main() {
    int n, w;
    scanf("%d %d", &n, &w);
    int q[n];
    for (int i = 0; i < n; i++) scanf("%d", &q[i]);
    printf("%s\n", will_it_fly(q, n, w) ? "True" : "False");
    return 0;
}

