#include <stdio.h>
#include <string.h>

int find_longest(char strs[][100], int n) {
    int max_len = 0, idx = 0;
    for (int i = 0; i < n; i++) {
        int len = strlen(strs[i]);
        if (len > max_len) {
            max_len = len;
            idx = i;
        }
    }
    return idx;
}

int main(void) {
    int n;
    scanf("%d", &n);
    char strs[n][100];
    for (int i = 0; i < n; i++) scanf("%s", strs[i]);
    int idx = find_longest(strs, n);
    printf("%s\n", strs[idx]);
    return 0;
}
