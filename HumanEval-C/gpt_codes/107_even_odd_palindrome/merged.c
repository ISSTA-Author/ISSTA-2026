#include <ctype.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int is_palindrome(int n) {
    int original = n;
    int reversed = 0;
    while (n > 0) {
        reversed = reversed * 10 + n % 10;
        n /= 10;
    }
    return original == reversed;
}

void even_odd_palindrome(int n, int *even_count, int *odd_count) {
    *even_count = 0;
    *odd_count = 0;
    
    for (int i = 1; i <= n; i++) {
        if (is_palindrome(i)) {
            if (i % 2 == 0) {
                (*even_count)++;
            } else {
                (*odd_count)++;
            }
        }
    }
}

void run(void) {

    int n;
    scanf("%d", &n);
    int even_count, odd_count;
    even_odd_palindrome(n, &even_count, &odd_count);
    printf("(%d, %d)\n", even_count, odd_count);
}

int main() {
    run();
    return 0;
}
