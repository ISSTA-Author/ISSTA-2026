#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

void change_base(int num, int base, char* result) {
    if (num == 0) {
        strcpy(result, "0");
        return;
    }
    char temp[100];
    int idx = 0;
    while (num > 0) {
        temp[idx++] = '0' + (num % base);
        num /= base;
    }
    for (int i = 0; i < idx; i++) {
        result[i] = temp[idx - 1 - i];
    }
    result[idx] = '\0';
}

int main() {
    int num, base;
    scanf("%d %d", &num, &base);
    char result[100];
    change_base(num, base, result);
    printf("%s\n", result);
    return 0;
}

