#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

int modp(int n, int p) {
    int result = 1;
    for (int i = 0; i < n; i++) {
        result = (result * 2) % p;
    }
    return result;
}

int main() {
    int n, p;
    scanf("%d %d", &n, &p);
    printf("%d\n", modp(n, p));
    return 0;
}

