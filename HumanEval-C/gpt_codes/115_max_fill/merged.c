#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <ctype.h>

int max_fill(int n, int m, int grid[][100], int capacity) {
    int total = 0;
    for (int i = 0; i < n; i++) {
        int row_sum = 0;
        for (int j = 0; j < m; j++) {
            row_sum += grid[i][j];
        }
        total += (row_sum + capacity - 1) / capacity;
    }
    return total;
}

int main() {
    int n, m, capacity;
    scanf("%d %d", &n, &m);
    int grid[100][100];
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            scanf("%d", &grid[i][j]);
        }
    }
    scanf("%d", &capacity);
    printf("%d\n", max_fill(n, m, grid, capacity));
    return 0;
}

