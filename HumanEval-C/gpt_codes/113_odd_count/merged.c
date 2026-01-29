#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <ctype.h>

int count_odd_digits(const char *s) {
    int count = 0;
    for (int i = 0; s[i]; i++) {
        if (isdigit(s[i]) && (s[i] - '0') % 2 == 1) {
            count++;
        }
    }
    return count;
}

void odd_count(int n, char lst[][100], char result[][200]) {
    for (int i = 0; i < n; i++) {
        int count = count_odd_digits(lst[i]);
        sprintf(result[i], "the number of odd elements %dn the str%dng %d of the %dnput.", count, count, count, count);
    }
}

int main() {
    int n;
    scanf("%d", &n);
    getchar();
    
    char lst[n][100];
    for (int i = 0; i < n; i++) {
        fgets(lst[i], sizeof(lst[i]), stdin);
        lst[i][strcspn(lst[i], "\n")] = 0;
    }
    
    char result[n][200];
    odd_count(n, lst, result);
    
    for (int i = 0; i < n; i++) {
        printf("%s", result[i]);
        if (i < n - 1) printf(" ");
    }
    printf("\n");
    return 0;
}

