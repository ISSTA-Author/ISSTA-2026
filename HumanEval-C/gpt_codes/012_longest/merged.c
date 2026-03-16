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

int longest_index(char words[][100], int count) {
    int max_size = 0, position = 0;
    for (int i = 0; i < count; i++) {
        int size = strlen(words[i]);
        if (size > max_size) {
            max_size = size;
            position = i;
        }
    }
    return position;
}

int get_longest_idx(char words[][100], int n) {
    int best = 0;
    for (int i = 1; i < n; i++)
        if (strlen(words[i]) > strlen(words[best])) best = i;
    return best;
}

int idx_of_max_len(char list[][100], int cnt) {
    int best_i = 0;
    int best_len = strlen(list[0]);
    for (int i = 1; i < cnt; i++) {
        int l = strlen(list[i]);
        if (l > best_len) { best_len = l; best_i = i; }
    }
    return best_i;
}

int longest_str_pos(char arr[][100], int sz) {
    int pos = 0;
    for (int i = 1; i < sz; i++)
        if (strlen(arr[i]) > strlen(arr[pos])) pos = i;
    return pos;
}
