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
