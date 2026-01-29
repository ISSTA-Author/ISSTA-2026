#include <stdio.h>

void parse_notes(char *s) {
    int i = 0, first = 1;
    while (s[i]) {
        if (!first) printf(" ");
        first = 0;
        if (s[i] == 'o' && s[i+1] == '|' && s[i+2] == '|') {
            printf("4");
            i += 3;
        } else if (s[i] == 'o' && s[i+1] == '|') {
            printf("2");
            i += 2;
        } else if (s[i] == 'o') {
            printf("1");
            i++;
        } else if (s[i] == '.' && s[i+1] == '|') {
            printf("1");
            i += 2;
        } else {
            i++;
        }
    }
    printf("\n");
}

int main(void) {
    char s[1000];
    scanf("%[^\n]", s);
    parse_notes(s);
    return 0;
}
