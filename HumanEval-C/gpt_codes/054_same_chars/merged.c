#include <stdio.h>
#include <string.h>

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

int equal_char_freq(char *a, char *b) {
    int f1[256]={0},f2[256]={0};
    for(int i=0;a[i];i++) f1[(int)a[i]]++;
    for(int i=0;b[i];i++) f2[(int)b[i]]++;
    for(int i=0;i<256;i++) if(f1[i]!=f2[i]) return 0;
    return 1;
}

int anagram_check(char *p, char *q) {
    int c1[256]={0},c2[256]={0};
    for(int i=0;p[i];i++) c1[(unsigned char)p[i]]++;
    for(int i=0;q[i];i++) c2[(unsigned char)q[i]]++;
    for(int i=0;i<256;i++) if(c1[i]!=c2[i]) return 0;
    return 1;
}

int chars_match(char *s1, char *s2) {
    int t1[256]={0},t2[256]={0};
    int i=0;
    while(s1[i]) t1[(unsigned char)s1[i++]]++;
    i=0;
    while(s2[i]) t2[(unsigned char)s2[i++]]++;
    for(int k=0;k<256;k++) if(t1[k]!=t2[k]) return 0;
    return 1;
}

int same_frequencies(char *x, char *y) {
    int a[256]={0},b[256]={0};
    for(int i=0;x[i];i++) a[(unsigned char)x[i]]++;
    for(int i=0;y[i];i++) b[(unsigned char)y[i]]++;
    for(int i=0;i<256;i++) if(a[i]!=b[i]) return 0;
    return 1;
}
