#include <stdio.h>
#include <string.h>

int get_num_value(char *word) {
    if (strcmp(word, "zero") == 0) return 0;
    if (strcmp(word, "one") == 0) return 1;
    if (strcmp(word, "two") == 0) return 2;
    if (strcmp(word, "three") == 0) return 3;
    if (strcmp(word, "four") == 0) return 4;
    if (strcmp(word, "five") == 0) return 5;
    if (strcmp(word, "six") == 0) return 6;
    if (strcmp(word, "seven") == 0) return 7;
    if (strcmp(word, "eight") == 0) return 8;
    if (strcmp(word, "nine") == 0) return 9;
    return -1;
}

void sort_numbers(char *s) {
    char words[100][20];
    int count = 0;
    char *token = strtok(s, " ");
    while (token) {
        strcpy(words[count++], token);
        token = strtok(NULL, " ");
    }
    for (int i = 0; i < count-1; i++) {
        for (int j = i+1; j < count; j++) {
            if (get_num_value(words[i]) > get_num_value(words[j])) {
                char temp[20];
                strcpy(temp, words[i]);
                strcpy(words[i], words[j]);
                strcpy(words[j], temp);
            }
        }
    }
    for (int i = 0; i < count; i++) {
        printf("%s", words[i]);
        if (i < count-1) printf(" ");
    }
    printf("\n");
}

int main(void) {
    char s[1000];
    scanf("%[^\n]", s);
    sort_numbers(s);
    return 0;
}
