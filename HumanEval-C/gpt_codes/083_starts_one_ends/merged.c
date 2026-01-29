#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <ctype.h>

int starts_one_ends(int n) {
    if (n == 1) return 1;
    int result = 1;
    for (int i = 1; i < n; i++) {
        result *= 10;
    }
    return 18 * result;
}

int main() {
    int n;
    scanf("%d", &n);
    printf("%d\n", starts_one_ends(n));
    return 0;
}

