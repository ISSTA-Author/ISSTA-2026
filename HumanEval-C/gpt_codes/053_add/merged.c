#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

int add(int x, int y) {
    return x + y;
}

int main() {
    int x, y;
    scanf("%d %d", &x, &y);
    printf("%d\n", add(x, y));
    return 0;
}

