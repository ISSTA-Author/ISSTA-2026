#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

int same_chars(char* s1, char* s2) {
    int freq1[256] = {0}, freq2[256] = {0};
    for (int i = 0; s1[i]; i++) freq1[(int)s1[i]]++;
    for (int i = 0; s2[i]; i++) freq2[(int)s2[i]]++;
    for (int i = 0; i < 256; i++) {
        if (freq1[i] != freq2[i]) return 0;
    }
    return 1;
}

int main() {
    char s1[1000], s2[1000];
    if (fgets(s1, sizeof(s1), stdin)) s1[strcspn(s1, "\n")] = 0;
    else s1[0] = 0;
    if (fgets(s2, sizeof(s2), stdin)) s2[strcspn(s2, "\n")] = 0;
    else s2[0] = 0;
    printf("%s\n", same_chars(s1, s2) ? "True" : "False");
    return 0;
}

