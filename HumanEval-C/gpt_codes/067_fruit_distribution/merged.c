#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

int fruit_distribution(char* s, int n) {
    int apples = 0, oranges = 0;
    sscanf(s, "%d apples and %d oranges", &apples, &oranges);
    return n - apples - oranges;
}

int main() {
    char s[1000];
    int n;
    if (fgets(s, sizeof(s), stdin)) {
        s[strcspn(s, "\n")] = 0;
    }
    scanf("%d", &n);
    printf("%d\n", fruit_distribution(s, n));
    return 0;
}

