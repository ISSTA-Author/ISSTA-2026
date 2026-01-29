#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

int iscube(int a) {
    if (a < 0) a = -a;
    int cube_root = (int)round(pow(a, 1.0/3.0));
    return cube_root * cube_root * cube_root == a;
}

int main() {
    int a;
    scanf("%d", &a);
    printf("%s\n", iscube(a) ? "True" : "False");
    return 0;
}

