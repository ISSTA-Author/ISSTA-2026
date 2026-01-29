#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <ctype.h>

void histogram(const char *test, char result[][100], int *result_size) {
    int count[256] = {0};
    int max_count = 0;
    char words[100][100];
    int word_count = 0;
    
    char temp[1000];
    strcpy(temp, test);
    
    char *token = strtok(temp, " ");
    while (token != NULL) {
        strcpy(words[word_count++], token);
        count[(int)token[0]]++;
        if (count[(int)token[0]] > max_count) {
            max_count = count[(int)token[0]];
        }
        token = strtok(NULL, " ");
    }
    
    *result_size = 0;
    for (int i = 0; i < word_count; i++) {
        if (count[(int)words[i][0]] == max_count) {
            int already_added = 0;
            for (int j = 0; j < *result_size; j++) {
                if (strcmp(result[j], words[i]) == 0) {
                    already_added = 1;
                    break;
                }
            }
            if (!already_added) {
                sprintf(result[*result_size], "%s:%d", words[i], max_count);
                (*result_size)++;
            }
        }
    }
}

int main() {
    char test[10000];
    fgets(test, sizeof(test), stdin);
    test[strcspn(test, "\n")] = 0;
    
    if (strlen(test) == 0) {
        printf("\n");
        return 0;
    }
    
    char result[100][100];
    int result_size;
    histogram(test, result, &result_size);
    
    for (int i = 0; i < result_size; i++) {
        printf("%s", result[i]);
        if (i < result_size - 1) printf(" ");
    }
    printf("\n");
    return 0;
}

