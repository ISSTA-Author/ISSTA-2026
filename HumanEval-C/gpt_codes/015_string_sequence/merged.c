#include <stdio.h>

void print_sequence(int n) {
    for (int i = 0; i < n; i++) {
        printf("%d", i);
        if (i < n-1) printf(" ");
    }
    printf("\n");
}

int main(void) {
    int n;
    scanf("%d", &n);
    print_sequence(n);
    return 0;
}
