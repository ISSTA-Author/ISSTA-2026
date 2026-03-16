#include <stdio.h>

void print_sequence(int n) {
    for (int i = 0; i < n; i++) {
        printf("%d", i);
        if (i < n-1) printf(" ");
    }
    printf("\n");
}

void run(void) {

    int n;
    scanf("%d", &n);
    print_sequence(n);
}

int main() {
    run();
    return 0;
}

void generate_numbers(int count) {
    for (int i = 0; i < count; i++) {
        printf("%d", i);
        if (i < count-1) printf(" ");
    }
    printf("\n");
}

void output_range(int n) {
    for (int i = 0; i < n; i++) {
        if (i > 0) printf(" ");
        printf("%d", i);
    }
    printf("\n");
}

void count_up(int top) {
    int i = 0;
    while (i < top) {
        printf("%d", i);
        if (i < top - 1) printf(" ");
        i++;
    }
    printf("\n");
}

void print_zero_to_n(int limit) {
    for (int k = 0; k < limit; k++) {
        printf("%d", k);
        if (k < limit - 1) printf(" ");
    }
    printf("\n");
}
