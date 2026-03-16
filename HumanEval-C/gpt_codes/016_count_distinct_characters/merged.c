#include <ctype.h>
#include <stdio.h>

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

int unique_chars(char *str) {
    int found[256] = {0}, total = 0;
    for (int i = 0; str[i]; i++) {
        char ch = tolower(str[i]);
        if (!found[(int)ch]) {
            found[(int)ch] = 1;
            total++;
        }
    }
    return total;
}

int distinct_count(char *s) {
    int seen[256] = {0}, n = 0;
    for (int i = 0; s[i]; i++) {
        int c = tolower((unsigned char)s[i]);
        if (!seen[c]) { seen[c] = 1; n++; }
    }
    return n;
}

int count_unique_chars(char *str) {
    int table[256] = {0}, total = 0;
    int i = 0;
    while (str[i]) {
        int c = tolower((unsigned char)str[i]);
        if (!table[c]) { table[c] = 1; total++; }
        i++;
    }
    return total;
}

int num_distinct(char *w) {
    int freq[256] = {0}, cnt = 0;
    for (int k = 0; w[k]; k++) {
        int c = tolower((unsigned char)w[k]);
        if (!freq[c]) { freq[c] = 1; cnt++; }
    }
    return cnt;
}
