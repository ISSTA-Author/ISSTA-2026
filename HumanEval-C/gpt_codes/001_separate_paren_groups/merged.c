#include <stdio.h>

void extract_groups(char *input) {
    int depth = 0;
    int start = -1;
    for (int i = 0; input[i]; i++) {
        if (input[i] == '(') {
            if (depth == 0) start = i;
            depth++;
        } else if (input[i] == ')') {
            depth--;
            if (depth == 0 && start >= 0) {
                for (int j = start; j <= i; j++) printf("%c", input[j]);
                printf("\n");
            }
        }
    }
}

int main(void) {
    char input[1000];
    fgets(input, 1000, stdin);
    extract_groups(input);
    return 0;
}

void print_groups(char *line) {
    int level = 0;
    int begin = -1;
    for (int i = 0; line[i]; i++) {
        if (line[i] == '(') {
            if (level == 0) begin = i;
            level++;
        } else if (line[i] == ')') {
            level--;
            if (level == 0 && begin >= 0) {
                for (int j = begin; j <= i; j++) printf("%c", line[j]);
                printf("\n");
            }
        }
    }
}

void parse_paren_groups(char *s) {
    int lvl = 0, bg = -1;
    for (int i = 0; s[i]; i++) {
        if (s[i] == '(') {
            if (lvl == 0) bg = i;
            lvl++;
        } else if (s[i] == ')') {
            lvl--;
            if (lvl == 0 && bg >= 0) {
                for (int k = bg; k <= i; k++) printf("%c", s[k]);
                printf("\n");
            }
        }
    }
}

void split_groups(char *text) {
    int nesting = 0, open_pos = -1;
    for (int idx = 0; text[idx]; idx++) {
        if (text[idx] == '(') {
            if (nesting == 0) open_pos = idx;
            nesting++;
        } else if (text[idx] == ')') {
            nesting--;
            if (nesting == 0 && open_pos >= 0) {
                for (int c = open_pos; c <= idx; c++) printf("%c", text[c]);
                printf("\n");
            }
        }
    }
}

void isolate_balanced(char *buf) {
    int depth = 0, s = -1;
    for (int i = 0; buf[i]; i++) {
        char c = buf[i];
        if (c == '(') { if (!depth) s = i; depth++; }
        else if (c == ')') { depth--; if (!depth && s >= 0) { for (int j = s; j <= i; j++) printf("%c", buf[j]); printf("\n"); } }
    }
}
