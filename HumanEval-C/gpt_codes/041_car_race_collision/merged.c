#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

int car_race_collision(int n) {
    return n * n;
}

int main() {
    int n;
    scanf("%d", &n);
    printf("%d\n", car_race_collision(n));
    return 0;
}

