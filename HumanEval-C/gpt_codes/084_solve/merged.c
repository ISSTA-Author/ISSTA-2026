#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <ctype.h>

int has_letter(const char *s) {
    for (int i = 0; s[i]; i++) {
        if (isalpha(s[i])) return 1;
    }
    return 0;
}

void solve(char *s) {
    if (!has_letter(s)) {
        int len = strlen(s);
        for (int i = 0; i < len / 2; i++) {
            char tmp = s[i];
            s[i] = s[len - 1 - i];
            s[len - 1 - i] = tmp;
        }
    } else {
        for (int i = 0; s[i]; i++) {
            if (islower(s[i])) s[i] = toupper(s[i]);
            else if (isupper(s[i])) s[i] = tolower(s[i]);
        }
    }
}

int main() {
    char s[1000];
    fgets(s, sizeof(s), stdin);
    s[strcspn(s, "\n")] = 0;
    solve(s);
    printf("%s\n", s);
    return 0;
}

