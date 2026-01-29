#include <ctype.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int is_vowel(char c) {
    return c == 'A' || c == 'E' || c == 'I' || c == 'O' || c == 'U';
}

int count_upper(const char *s) {
    int count = 0;
    for (int i = 0; s[i]; i += 2) {
        if (is_vowel(s[i])) {
            count++;
        }
    }
    return count;
}

void run(void) {

    char s[10000];
    fgets(s, sizeof(s), stdin);
    s[strcspn(s, "\n")] = 0;
    printf("%d\n", count_upper(s));
}

int main() {
    run();
    return 0;
}
