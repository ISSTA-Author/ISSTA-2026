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

void output_all_prefixes(char *str) {
    int size = strlen(str);
    for (int i = 1; i <= size; i++) {
        for (int j = 0; j < i; j++) printf("%c", str[j]);
        if (i < size) printf(" ");
    }
    printf("\n");
}

void show_prefixes(char *s) {
    int n = strlen(s);
    for (int i = 1; i <= n; i++) {
        for (int j = 0; j < i; j++) printf("%c", s[j]);
        if (i < n) printf(" ");
    }
    printf("\n");
}

void emit_prefixes(char *str) {
    int sz = strlen(str);
    int i = 1;
    while (i <= sz) {
        for (int k = 0; k < i; k++) printf("%c", str[k]);
        if (i < sz) printf(" ");
        i++;
    }
    printf("\n");
}

void list_prefixes(char *w) {
    int n = strlen(w);
    for (int len = 1; len <= n; len++) {
        for (int p = 0; p < len; p++) printf("%c", w[p]);
        if (len < n) printf(" ");
    }
    printf("\n");
}
