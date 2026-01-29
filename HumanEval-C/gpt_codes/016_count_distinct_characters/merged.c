#include <stdio.h>
#include <ctype.h>

int count_distinct(char *s) {
    int seen[256] = {0}, count = 0;
    for (int i = 0; s[i]; i++) {
        char c = tolower(s[i]);
        if (!seen[(int)c]) {
            seen[(int)c] = 1;
            count++;
        }
    }
    return count;
}

int main(void) {
    char s[1000];
    scanf("%s", s);
    printf("%d\n", count_distinct(s));
    return 0;
}
