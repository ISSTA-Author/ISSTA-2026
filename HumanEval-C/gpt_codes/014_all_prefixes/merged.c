#include <stdio.h>
#include <string.h>

void print_prefixes(char *s) {
    int len = strlen(s);
    for (int i = 1; i <= len; i++) {
        for (int j = 0; j < i; j++) printf("%c", s[j]);
        if (i < len) printf(" ");
    }
    printf("\n");
}

int main(void) {
    char s[1000];
    scanf("%s", s);
    print_prefixes(s);
    return 0;
}
