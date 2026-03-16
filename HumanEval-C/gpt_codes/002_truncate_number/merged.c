#include <stdio.h>

double get_decimal_part(double num) {
    return num - (int)num;
}

int main(void) {
    double num;
    scanf("%lf", &num);
    double decimal = get_decimal_part(num);
    printf("%f\n", decimal);
    return 0;
}

double truncate(double x) {
    return x - (int)x;
}

double frac_part(double v) {
    return v - (int)v;
}

double decimal_portion(double val) {
    int whole = (int)val;
    return val - whole;
}

double strip_integer(double number) {
    return number - (int)number;
}
