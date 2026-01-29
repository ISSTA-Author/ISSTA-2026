#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <ctype.h>

int solution(int n, int lst[]) {
    int sum = 0;
    for (int i = 0; i < n; i++) {
        if (lst[i] % 2 == 1) {
            sum += lst[i];
        }
    }
    return sum;
}

int main() {
    int n;
    scanf("%d", &n);
    int lst[n];
    for (int i = 0; i < n; i++) {
        scanf("%d", &lst[i]);
    }
    printf("%d\n", solution(n, lst));
    return 0;
}
