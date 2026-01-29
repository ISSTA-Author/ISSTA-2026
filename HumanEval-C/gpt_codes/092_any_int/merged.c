#include <ctype.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int any_int(double x, double y, double z) {
    int ix = (int)x, iy = (int)y, iz = (int)z;
    if (x != ix || y != iy || z != iz) return 0;
    return (ix + iy == iz) || (ix + iz == iy) || (iy + iz == ix);
}

void run(void) {

    double x, y, z;
    scanf("%lf %lf %lf", &x, &y, &z);
    printf("%s\n", any_int(x, y, z) ? "True" : "False");
}

int main() {
    run();
    return 0;
}
