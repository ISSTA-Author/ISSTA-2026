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
