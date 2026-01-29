#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

void remove_vowels(char* str, char* result) {
    int j = 0;
    for (int i = 0; str[i]; i++) {
        char c = str[i];
        if (c != 'a' && c != 'e' && c != 'i' && c != 'o' && c != 'u' &&
            c != 'A' && c != 'E' && c != 'I' && c != 'O' && c != 'U') {
            result[j++] = c;
        }
    }
    result[j] = '\0';
}

int main() {
    char str[1000], result[1000];
    if (fgets(str, sizeof(str), stdin)) {
        str[strcspn(str, "\n")] = 0;
    } else {
        str[0] = 0;
    }
    remove_vowels(str, result);
    printf("%s\n", result);
    return 0;
}

