#include <stdio.h>

void extract_groups(char *input) {
    int depth = 0;
    int start = -1;
    for (int i = 0; input[i]; i++) {
        if (input[i] == '(') {
            if (depth == 0) start = i;
            depth++;
        } else if (input[i] == ')') {
            depth--;
            if (depth == 0 && start >= 0) {
                for (int j = start; j <= i; j++) printf("%c", input[j]);
                printf("\n");
            }
        }
    }
}

int main(void) {
    char input[1000];
    fgets(input, 1000, stdin);
    extract_groups(input);
    return 0;
}
