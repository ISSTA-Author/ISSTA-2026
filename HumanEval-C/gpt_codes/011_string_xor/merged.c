#include <stdio.h>
#include <string.h>

void xor_strings(char *a, char *b) {
    int len = strlen(a);
    for (int i = 0; i < len; i++) {
        printf("%c", (a[i] == b[i]) ? '0' : '1');
    }
    printf("\n");
}

int main(void) {
    char a[1000], b[1000];
    scanf("%s %s", a, b);
    xor_strings(a, b);
    return 0;
}
