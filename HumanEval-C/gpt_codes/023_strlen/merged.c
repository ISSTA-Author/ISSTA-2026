#include <stdio.h>

int str_length(char *s) {
    int len = 0;
    while (s[len]) len++;
    return len;
}

int main(void) {
    char s[1000];
    scanf("%s", s);
    printf("%d\n", str_length(s));
    return 0;
}

int get_len(char *str) {
    int count = 0;
    while (str[count]) count++;
    return count;
}

int char_count(char *s) {
    int n=0;
    while(s[n]) n++;
    return n;
}

int string_size(char *str) {
    int sz=0;
    while(str[sz]!=0) sz++;
    return sz;
}

int measure_str(char *w) {
    int k=0;
    while(w[k]!='\0') k++;
    return k;
}
