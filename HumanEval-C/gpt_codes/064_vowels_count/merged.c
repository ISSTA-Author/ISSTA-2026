#include <ctype.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int vowels_count(char* s) {
    int count = 0;
    int len = strlen(s);
    for (int i = 0; i < len; i++) {
        char c = s[i];
        if (c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u' ||
            c == 'A' || c == 'E' || c == 'I' || c == 'O' || c == 'U') {
            count++;
        }
    }
    if (len > 0 && (s[len-1] == 'y' || s[len-1] == 'Y')) count++;
    return count;
}

void run(void) {

    char s[1000];
    if (fgets(s, sizeof(s), stdin)) {
        s[strcspn(s, "\n")] = 0;
    } else {
        s[0] = 0;
    }
    printf("%d\n", vowels_count(s));
}

int main() {
    run();
    return 0;
}

int vowels_count(char* s) {
    int count = 0;
    int len = strlen(s);
    for (int i = 0; i < len; i++) {
        char c = s[i];
        if (c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u' ||
            c == 'A' || c == 'E' || c == 'I' || c == 'O' || c == 'U') {
            count++;
        }
    }
    if (len > 0 && (s[len-1] == 'y' || s[len-1] == 'Y')) count++;
    return count;
}

int vowels_count(char* s) {
    int count = 0;
    int len = strlen(s);
    for (int i = 0; i < len; i++) {
        char c = s[i];
        if (c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u' ||
            c == 'A' || c == 'E' || c == 'I' || c == 'O' || c == 'U') {
            count++;
        }
    }
    if (len > 0 && (s[len-1] == 'y' || s[len-1] == 'Y')) count++;
    return count;
}

int vowels_count(char* s) {
    int count = 0;
    int len = strlen(s);
    for (int i = 0; i < len; i++) {
        char c = s[i];
        if (c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u' ||
            c == 'A' || c == 'E' || c == 'I' || c == 'O' || c == 'U') {
            count++;
        }
    }
    if (len > 0 && (s[len-1] == 'y' || s[len-1] == 'Y')) count++;
    return count;
}

int vowels_count(char* s) {
    int count = 0;
    int len = strlen(s);
    for (int i = 0; i < len; i++) {
        char c = s[i];
        if (c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u' ||
            c == 'A' || c == 'E' || c == 'I' || c == 'O' || c == 'U') {
            count++;
        }
    }
    if (len > 0 && (s[len-1] == 'y' || s[len-1] == 'Y')) count++;
    return count;
}
