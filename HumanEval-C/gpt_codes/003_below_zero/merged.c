#include <stdio.h>

int check_balance(int *ops, int n) {
    int balance = 0;
    for (int i = 0; i < n; i++) {
        balance += ops[i];
        if (balance < 0) return 1;
    }
    return 0;
}

int main(void) {
    int n;
    scanf("%d", &n);
    int ops[n];
    for (int i = 0; i < n; i++) scanf("%d", &ops[i]);
    if (check_balance(ops, n)) {
        printf("True\n");
    } else {
        printf("False\n");
    }
    return 0;
}
