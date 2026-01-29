#include <ctype.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int closest_integer(const char *value) {
    double val = atof(value);
    double frac = val - floor(val);
    if (frac == 0.5) {
        return (int)ceil(val);
    } else if (frac == -0.5) {
        return (int)ceil(val);
    } else {
        return (int)round(val);
    }
}

void run(void) {

    char value[1000];
    fgets(value, sizeof(value), stdin);
    value[strcspn(value, "\n")] = 0;
    printf("%d\n", closest_integer(value));
}

int main() {
    run();
    return 0;
}
