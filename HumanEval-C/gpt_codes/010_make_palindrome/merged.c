#include <stdio.h>
#include <string.h>

int is_palindrome(char *s) {
    int len = strlen(s);
    for (int i = 0; i < len/2; i++)
        if (s[i] != s[len-1-i]) return 0;
    return 1;
}

void make_palindrome(char *s) {
    int len = strlen(s);
    for (int i = 0; i <= len; i++) {
        char test[2000];
        strcpy(test, s);
        for (int j = len-i-1; j >= 0; j--) {
            test[len + (len-i-1-j)] = s[j];
        }
        test[len + len-i] = '\0';
        if (is_palindrome(test)) {
            printf("%s\n", test);
            return;
        }
    }
}

int main(void) {
    char s[1000];
    scanf("%s", s);
    make_palindrome(s);
    return 0;
}
