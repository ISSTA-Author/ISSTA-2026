#include <stdio.h>
#include <string.h>

void filter_strings(char strs[][100], int n, char *substr) {
    int count = 0;
    for (int i = 0; i < n; i++) {
        if (strstr(strs[i], substr) != NULL) {
            if (count > 0) printf(" ");
            printf("%s", strs[i]);
            count++;
        }
    }
    printf("\n");
}

int main(void) {
    int n;
    char substr[100];
    scanf("%d %s", &n, substr);
    char strs[n][100];
    for (int i = 0; i < n; i++) scanf("%s", strs[i]);
    filter_strings(strs, n, substr);
    return 0;
}

void find_matching(char words[][100], int count, char *pattern) {
    int found = 0;
    for (int i = 0; i < count; i++) {
        if (strstr(words[i], pattern)) {
            if (found > 0) printf(" ");
            printf("%s", words[i]);
            found++;
        }
    }
    printf("\n");
}

void keep_containing(char words[][100], int n, char *sub) {
    int first = 1;
    for (int i = 0; i < n; i++) {
        if (strstr(words[i], sub)) {
            if (!first) printf(" ");
            printf("%s", words[i]);
            first = 0;
        }
    }
    printf("\n");
}

void select_with_substr(char items[][100], int cnt, char *needle) {
    int idx = 0;
    for (int i = 0; i < cnt; i++) {
        if (strstr(items[i], needle) != NULL) {
            if (idx > 0) printf(" ");
            printf("%s", items[i]);
            idx++;
        }
    }
    printf("\n");
}

void match_substring(char strs[][100], int sz, char *pat) {
    int cnt = 0;
    for (int i = 0; i < sz; i++) {
        if (strstr(strs[i], pat)) {
            if (cnt > 0) printf(" ");
            printf("%s", strs[i]);
            cnt++;
        }
    }
    printf("\n");
}
