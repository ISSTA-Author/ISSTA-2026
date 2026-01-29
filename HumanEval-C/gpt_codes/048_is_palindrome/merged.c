#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

int is_palindrome(char* str) {
    int len = strlen(str);
    for (int i = 0; i < len / 2; i++) {
        if (str[i] != str[len - 1 - i]) return 0;
    }
    return 1;
}

int main() {
    char str[1000];
    if (fgets(str, sizeof(str), stdin)) {
        str[strcspn(str, "\n")] = 0;
    } else {
        str[0] = 0;
    }
    printf("%s\n", is_palindrome(str) ? "True" : "False");
    return 0;
}

