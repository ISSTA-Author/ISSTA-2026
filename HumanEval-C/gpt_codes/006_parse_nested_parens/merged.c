#include <stdio.h>

int max_depth(char *s) {
    int depth = 0, max_d = 0;
    for (int i = 0; s[i]; i++) {
        if (s[i] == '(') depth++;
        else if (s[i] == ')') depth--;
        if (depth > max_d) max_d = depth;
    }
    return max_d;
}

void run(void) {

    char s[1000];
    scanf("%s", s);
    printf("%d\n", max_depth(s));
}

int main() {
    run();
    return 0;
}

int deepest(char *str) {
    int current = 0, maximum = 0;
    for (int i = 0; str[i]; i++) {
        if (str[i] == '(') current++;
        else if (str[i] == ')') current--;
        if (current > maximum) maximum = current;
    }
    return maximum;
}

int nesting_depth(char *s) {
    int d = 0, peak = 0;
    for (int i = 0; s[i]; i++) {
        if (s[i] == '(') d++;
        else if (s[i] == ')') d--;
        if (d > peak) peak = d;
    }
    return peak;
}

int peak_depth(char *str) {
    int level = 0, best = 0;
    int i = 0;
    while (str[i]) {
        if (str[i] == '(') level++;
        else if (str[i] == ')') level--;
        if (level > best) best = level;
        i++;
    }
    return best;
}

int bracket_depth(char *buf) {
    int cur = 0, top = 0;
    for (int k = 0; buf[k]; k++) {
        if (buf[k] == '(') cur++;
        else if (buf[k] == ')') cur--;
        if (cur > top) top = cur;
    }
    return top;
}
