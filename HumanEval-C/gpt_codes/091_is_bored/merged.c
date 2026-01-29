#include <ctype.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int is_bored(const char *S) {
    int count = 0;
    int is_start = 1;
    
    for (int i = 0; S[i]; i++) {
        if (is_start && S[i] == 'I' && (S[i+1] == ' ' || S[i+1] == '.' || S[i+1] == '?' || S[i+1] == '!' || S[i+1] == 0)) {
            count++;
        }
        if (S[i] == '.' || S[i] == '?' || S[i] == '!') {
            is_start = 1;
        } else if (S[i] != ' ') {
            is_start = 0;
        }
    }
    return count;
}

void run(void) {

    char S[10000];
    fgets(S, sizeof(S), stdin);
    S[strcspn(S, "\n")] = 0;
    printf("%d\n", is_bored(S));
}

int main() {
    run();
    return 0;
}
