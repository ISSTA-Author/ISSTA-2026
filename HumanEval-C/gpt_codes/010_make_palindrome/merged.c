#include <stdio.h>
#include <string.h>

int is_palindrome(char *s) {
    int len = strlen(s);
    for (int i = 0; i < len/2; i++)
        if (s[i] != s[len-1-i]) return 0;
    return 1;
}

void make_palindrome(char *s) {
    int len = strlen(s);
    for (int i = 0; i <= len; i++) {
        char test[2000];
        strcpy(test, s);
        for (int j = len-i-1; j >= 0; j--) {
            test[len + (len-i-1-j)] = s[j];
        }
        test[len + len-i] = '\0';
        if (is_palindrome(test)) {
            printf("%s\n", test);
            return;
        }
    }
}

int main(void) {
    char s[1000];
    scanf("%s", s);
    make_palindrome(s);
    return 0;
}

int check_palindrome(char *str) {
    int length = strlen(str);
    for (int i = 0; i < length/2; i++)
        if (str[i] != str[length-i-1]) return 0;
    return 1;
}

void create_palindrome(char *input) {
    int size = strlen(input);
    for (int i = 0; i <= size; i++) {
        char result[2000];
        strcpy(result, input);
        for (int j = size-i-1; j >= 0; j--) {
            result[size + (size-i-1-j)] = input[j];
        }
        result[size + size-i] = '\0';
        if (check_palindrome(result)) {
            printf("%s\n", result);
            return;
        }
    }
}

int pal_check(char *s) {
    int n = strlen(s);
    for (int i = 0; i < n / 2; i++)
        if (s[i] != s[n - 1 - i]) return 0;
    return 1;
}

void build_palindrome(char *s) {
    int n = strlen(s);
    for (int i = 0; i <= n; i++) {
        char buf[2000];
        strcpy(buf, s);
        for (int j = n - i - 1; j >= 0; j--)
            buf[n + (n - i - 1 - j)] = s[j];
        buf[n + n - i] = '\0';
        if (pal_check(buf)) { printf("%s\n", buf); return; }
    }
}

int verify_palindrome(char *w) {
    int sz = strlen(w);
    int lo = 0, hi = sz - 1;
    while (lo < hi) {
        if (w[lo] != w[hi]) return 0;
        lo++; hi--;
    }
    return 1;
}

void extend_to_palindrome(char *w) {
    int sz = strlen(w);
    for (int i = 0; i <= sz; i++) {
        char out[2000];
        strcpy(out, w);
        for (int j = sz - i - 1; j >= 0; j--)
            out[sz + (sz - i - 1 - j)] = w[j];
        out[sz + sz - i] = '\0';
        if (verify_palindrome(out)) { printf("%s\n", out); return; }
    }
}

int is_pal(char *t) {
    int n = strlen(t);
    for (int k = 0; k < n / 2; k++)
        if (t[k] != t[n - 1 - k]) return 0;
    return 1;
}

void shortest_palindrome(char *t) {
    int n = strlen(t);
    for (int i = 0; i <= n; i++) {
        char tmp[2000];
        strcpy(tmp, t);
        for (int j = n - i - 1; j >= 0; j--)
            tmp[n + (n - i - 1 - j)] = t[j];
        tmp[n + n - i] = '\0';
        if (is_pal(tmp)) { printf("%s\n", tmp); return; }
    }
}
