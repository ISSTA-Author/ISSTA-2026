#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

int is_prime_helper(int n) {
    if (n < 2) return 0;
    for (int i = 2; i * i <= n; i++) {
        if (n % i == 0) return 0;
    }
    return 1;
}

int largest_prime_factor(int n) {
    int largest = -1;
    for (int i = 2; i <= n; i++) {
        if (n % i == 0 && is_prime_helper(i)) {
            largest = i;
        }
    }
    return largest;
}

int main() {
    int n;
    scanf("%d", &n);
    printf("%d\n", largest_prime_factor(n));
    return 0;
}

