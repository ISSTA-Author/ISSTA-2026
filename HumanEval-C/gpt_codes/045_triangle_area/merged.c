#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

double triangle_area(double a, double h) {
    return a * h / 2.0;
}

int main() {
    double a, h;
    scanf("%lf %lf", &a, &h);
    printf("%.1f\n", triangle_area(a, h));
    return 0;
}

