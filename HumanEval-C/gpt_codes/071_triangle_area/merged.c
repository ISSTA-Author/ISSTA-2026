#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

double triangle_area(double a, double b, double c) {
    if (a + b <= c || a + c <= b || b + c <= a) return -1;
    double s = (a + b + c) / 2.0;
    return sqrt(s * (s - a) * (s - b) * (s - c));
}

int main() {
    double a, b, c;
    scanf("%lf %lf %lf", &a, &b, &c);
    double area = triangle_area(a, b, c);
    if (area == -1) {
        printf("-1\n");
    } else {
        printf("%.2f\n", area);
    }
    return 0;
}

