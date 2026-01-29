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
