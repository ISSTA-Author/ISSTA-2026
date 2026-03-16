#include <stdio.h>
#include <string.h>

int count_occurrences(char *str, char *substr) {
    int count = 0, len = strlen(substr);
    for (int i = 0; str[i]; i++) {
        int match = 1;
        for (int j = 0; j < len; j++) {
            if (str[i+j] != substr[j]) {
                match = 0;
                break;
            }
        }
        if (match) count++;
    }
    return count;
}

int main(void) {
    char str[1000], substr[1000];
    scanf("%s %s", str, substr);
    printf("%d\n", count_occurrences(str, substr));
    return 0;
}

int find_count(char *text, char *pattern) {
    int total = 0, plen = strlen(pattern);
    for (int i = 0; text[i]; i++) {
        int found = 1;
        for (int j = 0; j < plen; j++) {
            if (text[i+j] != pattern[j]) {
                found = 0;
                break;
            }
        }
        if (found) total++;
    }
    return total;
}

int overlap_count(char *hay, char *needle) {
    int cnt = 0, nlen = strlen(needle);
    for (int i = 0; hay[i]; i++) {
        int ok = 1;
        for (int j = 0; j < nlen; j++) { if (hay[i+j] != needle[j]) { ok=0; break; } }
        if (ok) cnt++;
    }
    return cnt;
}

int substr_count(char *s, char *p) {
    int n = 0, pl = strlen(p);
    int i = 0;
    while (s[i]) {
        int match = 1;
        for (int k = 0; k < pl; k++) if (s[i+k] != p[k]) { match=0; break; }
        if (match) n++;
        i++;
    }
    return n;
}

int count_matches(char *text, char *pat) {
    int res = 0, plen = strlen(pat);
    for (int i = 0; text[i]; i++) {
        int found = 1;
        for (int j = 0; j < plen; j++) { if (text[i+j] != pat[j]) { found=0; break; } }
        if (found) res++;
    }
    return res;
}
