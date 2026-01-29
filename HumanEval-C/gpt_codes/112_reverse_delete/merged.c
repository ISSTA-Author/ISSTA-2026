#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <ctype.h>

int is_palindrome(const char *s) {
    int len = strlen(s);
    for (int i = 0; i < len / 2; i++) {
        if (s[i] != s[len - 1 - i]) return 0;
    }
    return 1;
}

void reverse_delete(const char *s, const char *c, char *result, int *is_pal) {
    int idx = 0;
    for (int i = 0; s[i]; i++) {
        int found = 0;
        for (int j = 0; c[j]; j++) {
            if (s[i] == c[j]) {
                found = 1;
                break;
            }
        }
        if (!found) {
            result[idx++] = s[i];
        }
    }
    result[idx] = 0;
    *is_pal = is_palindrome(result);
}

int main() {
    char s[10000], c[10000];
    fgets(s, sizeof(s), stdin);
    s[strcspn(s, "\n")] = 0;
    fgets(c, sizeof(c), stdin);
    c[strcspn(c, "\n")] = 0;
    
    char result[10000];
    int is_pal;
    reverse_delete(s, c, result, &is_pal);
    
    printf("(%s, %s)\n", result, is_pal ? "True" : "False");
    return 0;
}

