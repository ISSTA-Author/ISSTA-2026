#include <stdio.h>

int max_depth(char *s) {
    int depth = 0, max_d = 0;
    for (int i = 0; s[i]; i++) {
        if (s[i] == '(') depth++;
        else if (s[i] == ')') depth--;
        if (depth > max_d) max_d = depth;
    }
    return max_d;
}

int main(void) {
    char s[1000];
    scanf("%s", s);
    printf("%d\n", max_depth(s));
    return 0;
}
