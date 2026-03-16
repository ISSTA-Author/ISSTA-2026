#!/usr/bin/env python3
import json
import os

BASE_DIR = "/home/arpit/Desktop/ISSTA-2026/HumanEval-C/gpt_codes"

# ============================================================
# ADDITIONAL PROGRAMS FOR FORMAT-A PROBLEMS (000-039)
# Each entry: list of 3 programs (prog3, prog4, prog5)
# Each program: list of clauses in same order as existing ones
# clause format: {"clause_id": ..., "code": ..., "shared_variables": {}}
# ============================================================

ADDITIONAL_PROGRAMS = {}

# 000_has_close_elements  (2 clauses: logic + main)
ADDITIONAL_PROGRAMS["000"] = [
    {
        "includes": ["#include <stdio.h>", "#include <math.h>"],
        "clauses": [
            {"clause_id": "elements_within_range",
             "code": "int elements_within_range(double *vals, int sz, double thr) {\n    for (int p = 0; p < sz; p++) {\n        for (int q = p + 1; q < sz; q++) {\n            double d = vals[p] - vals[q];\n            if (d < 0) d = -d;\n            if (d < thr) return 1;\n        }\n    }\n    return 0;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int sz;\n    double thr;\n    scanf(\"%d %lf\", &sz, &thr);\n    double vals[sz];\n    for (int i = 0; i < sz; i++) scanf(\"%lf\", &vals[i]);\n    printf(\"%s\\n\", elements_within_range(vals, sz, thr) ? \"True\" : \"False\");\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>", "#include <math.h>"],
        "clauses": [
            {"clause_id": "nearby_pair_exists",
             "code": "int nearby_pair_exists(double *seq, int len, double limit) {\n    int i = 0;\n    while (i < len) {\n        int j = i + 1;\n        while (j < len) {\n            if (fabs(seq[i] - seq[j]) < limit) return 1;\n            j++;\n        }\n        i++;\n    }\n    return 0;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int len;\n    double limit;\n    scanf(\"%d %lf\", &len, &limit);\n    double seq[len];\n    for (int i = 0; i < len; i++) scanf(\"%lf\", &seq[i]);\n    printf(\"%s\\n\", nearby_pair_exists(seq, len, limit) ? \"True\" : \"False\");\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>", "#include <math.h>"],
        "clauses": [
            {"clause_id": "close_enough",
             "code": "int close_enough(double *items, int n, double eps) {\n    for (int a = 0; a < n - 1; a++) {\n        for (int b = a + 1; b < n; b++) {\n            if (fabs(items[a] - items[b]) < eps) return 1;\n        }\n    }\n    return 0;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int n;\n    double eps;\n    scanf(\"%d %lf\", &n, &eps);\n    double items[n];\n    for (int i = 0; i < n; i++) scanf(\"%lf\", &items[i]);\n    printf(\"%s\\n\", close_enough(items, n, eps) ? \"True\" : \"False\");\n    return 0;\n}"},
        ]
    },
]

# 001_separate_paren_groups (2 clauses: logic + main)
ADDITIONAL_PROGRAMS["001"] = [
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "parse_paren_groups",
             "code": "void parse_paren_groups(char *s) {\n    int lvl = 0, bg = -1;\n    for (int i = 0; s[i]; i++) {\n        if (s[i] == '(') {\n            if (lvl == 0) bg = i;\n            lvl++;\n        } else if (s[i] == ')') {\n            lvl--;\n            if (lvl == 0 && bg >= 0) {\n                for (int k = bg; k <= i; k++) printf(\"%c\", s[k]);\n                printf(\"\\n\");\n            }\n        }\n    }\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    char s[1000];\n    fgets(s, 1000, stdin);\n    parse_paren_groups(s);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "split_groups",
             "code": "void split_groups(char *text) {\n    int nesting = 0, open_pos = -1;\n    for (int idx = 0; text[idx]; idx++) {\n        if (text[idx] == '(') {\n            if (nesting == 0) open_pos = idx;\n            nesting++;\n        } else if (text[idx] == ')') {\n            nesting--;\n            if (nesting == 0 && open_pos >= 0) {\n                for (int c = open_pos; c <= idx; c++) printf(\"%c\", text[c]);\n                printf(\"\\n\");\n            }\n        }\n    }\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    char text[1000];\n    fgets(text, 1000, stdin);\n    split_groups(text);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "isolate_balanced",
             "code": "void isolate_balanced(char *buf) {\n    int depth = 0, s = -1;\n    for (int i = 0; buf[i]; i++) {\n        char c = buf[i];\n        if (c == '(') { if (!depth) s = i; depth++; }\n        else if (c == ')') { depth--; if (!depth && s >= 0) { for (int j = s; j <= i; j++) printf(\"%c\", buf[j]); printf(\"\\n\"); } }\n    }\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    char buf[1000];\n    fgets(buf, 1000, stdin);\n    isolate_balanced(buf);\n    return 0;\n}"},
        ]
    },
]

# 002_truncate_number (2 clauses: logic + main)
ADDITIONAL_PROGRAMS["002"] = [
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "frac_part",
             "code": "double frac_part(double v) {\n    return v - (int)v;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    double v;\n    scanf(\"%lf\", &v);\n    printf(\"%f\\n\", frac_part(v));\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "decimal_portion",
             "code": "double decimal_portion(double val) {\n    int whole = (int)val;\n    return val - whole;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    double val;\n    scanf(\"%lf\", &val);\n    printf(\"%f\\n\", decimal_portion(val));\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "strip_integer",
             "code": "double strip_integer(double number) {\n    return number - (int)number;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    double number;\n    scanf(\"%lf\", &number);\n    double res = strip_integer(number);\n    printf(\"%f\\n\", res);\n    return 0;\n}"},
        ]
    },
]

# 003_below_zero (3 clauses: logic + run + main)
ADDITIONAL_PROGRAMS["003"] = [
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "goes_below",
             "code": "int goes_below(int *txn, int len) {\n    int bal = 0;\n    for (int i = 0; i < len; i++) {\n        bal += txn[i];\n        if (bal < 0) return 1;\n    }\n    return 0;\n}"},
            {"clause_id": "run",
             "code": "void run(void) {\n\n    int len;\n    scanf(\"%d\", &len);\n    int txn[len];\n    for (int i = 0; i < len; i++) scanf(\"%d\", &txn[i]);\n    printf(\"%s\\n\", goes_below(txn, len) ? \"True\" : \"False\");\n}"},
            {"clause_id": "main",
             "code": "int main() {\n    run();\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "hits_negative",
             "code": "int hits_negative(int *entries, int num) {\n    int running = 0;\n    int idx = 0;\n    while (idx < num) {\n        running += entries[idx];\n        if (running < 0) return 1;\n        idx++;\n    }\n    return 0;\n}"},
            {"clause_id": "run",
             "code": "void run(void) {\n\n    int num;\n    scanf(\"%d\", &num);\n    int entries[num];\n    for (int i = 0; i < num; i++) scanf(\"%d\", &entries[i]);\n    printf(\"%s\\n\", hits_negative(entries, num) ? \"True\" : \"False\");\n}"},
            {"clause_id": "main",
             "code": "int main() {\n    run();\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "account_negative",
             "code": "int account_negative(int *ops, int cnt) {\n    int acc = 0;\n    for (int k = 0; k < cnt; k++) {\n        acc += ops[k];\n        if (acc < 0) return 1;\n    }\n    return 0;\n}"},
            {"clause_id": "run",
             "code": "void run(void) {\n\n    int cnt;\n    scanf(\"%d\", &cnt);\n    int ops[cnt];\n    for (int i = 0; i < cnt; i++) scanf(\"%d\", &ops[i]);\n    printf(\"%s\\n\", account_negative(ops, cnt) ? \"True\" : \"False\");\n}"},
            {"clause_id": "main",
             "code": "int main() {\n    run();\n    return 0;\n}"},
        ]
    },
]

# 004_mean_absolute_deviation (4 clauses: mean + mad + run + main)
ADDITIONAL_PROGRAMS["004"] = [
    {
        "includes": ["#include <stdio.h>", "#include <math.h>"],
        "clauses": [
            {"clause_id": "avg",
             "code": "double avg(double *v, int n) {\n    double s = 0;\n    for (int i = 0; i < n; i++) s += v[i];\n    return s / n;\n}"},
            {"clause_id": "abs_dev",
             "code": "double abs_dev(double *v, int n, double m) {\n    double s = 0;\n    for (int i = 0; i < n; i++) s += fabs(v[i] - m);\n    return s / n;\n}"},
            {"clause_id": "run",
             "code": "void run(void) {\n\n    int n;\n    scanf(\"%d\", &n);\n    double v[n];\n    for (int i = 0; i < n; i++) scanf(\"%lf\", &v[i]);\n    double m = avg(v, n);\n    printf(\"%f\\n\", abs_dev(v, n, m));\n}"},
            {"clause_id": "main",
             "code": "int main() {\n    run();\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>", "#include <math.h>"],
        "clauses": [
            {"clause_id": "compute_average",
             "code": "double compute_average(double *nums, int cnt) {\n    double tot = 0;\n    int k = 0;\n    while (k < cnt) { tot += nums[k]; k++; }\n    return tot / cnt;\n}"},
            {"clause_id": "compute_deviation",
             "code": "double compute_deviation(double *nums, int cnt, double av) {\n    double tot = 0;\n    for (int k = 0; k < cnt; k++) tot += fabs(nums[k] - av);\n    return tot / cnt;\n}"},
            {"clause_id": "run",
             "code": "void run(void) {\n\n    int cnt;\n    scanf(\"%d\", &cnt);\n    double nums[cnt];\n    for (int i = 0; i < cnt; i++) scanf(\"%lf\", &nums[i]);\n    double av = compute_average(nums, cnt);\n    printf(\"%f\\n\", compute_deviation(nums, cnt, av));\n}"},
            {"clause_id": "main",
             "code": "int main() {\n    run();\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>", "#include <math.h>"],
        "clauses": [
            {"clause_id": "get_mean",
             "code": "double get_mean(double *arr, int sz) {\n    double total = 0.0;\n    for (int i = 0; i < sz; i++) total += arr[i];\n    return total / sz;\n}"},
            {"clause_id": "get_mad",
             "code": "double get_mad(double *arr, int sz, double mu) {\n    double total = 0.0;\n    for (int i = 0; i < sz; i++) total += fabs(arr[i] - mu);\n    return total / sz;\n}"},
            {"clause_id": "run",
             "code": "void run(void) {\n\n    int sz;\n    scanf(\"%d\", &sz);\n    double arr[sz];\n    for (int i = 0; i < sz; i++) scanf(\"%lf\", &arr[i]);\n    double mu = get_mean(arr, sz);\n    printf(\"%f\\n\", get_mad(arr, sz, mu));\n}"},
            {"clause_id": "main",
             "code": "int main() {\n    run();\n    return 0;\n}"},
        ]
    },
]

# 005_intersperse (2 clauses: logic + main)
ADDITIONAL_PROGRAMS["005"] = [
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "insert_between",
             "code": "void insert_between(int *arr, int n, int sep) {\n    for (int i = 0; i < n; i++) {\n        printf(\"%d\", arr[i]);\n        if (i < n - 1) printf(\" %d\", sep);\n    }\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int n, sep;\n    scanf(\"%d %d\", &n, &sep);\n    int arr[n];\n    for (int i = 0; i < n; i++) scanf(\"%d\", &arr[i]);\n    insert_between(arr, n, sep);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "weave_delimiter",
             "code": "void weave_delimiter(int *vals, int len, int delim) {\n    int i = 0;\n    while (i < len) {\n        printf(\"%d\", vals[i]);\n        if (i < len - 1) printf(\" %d\", delim);\n        i++;\n    }\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int len, delim;\n    scanf(\"%d %d\", &len, &delim);\n    int vals[len];\n    for (int i = 0; i < len; i++) scanf(\"%d\", &vals[i]);\n    weave_delimiter(vals, len, delim);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "place_separator",
             "code": "void place_separator(int *nums, int cnt, int s) {\n    for (int k = 0; k < cnt; k++) {\n        if (k > 0) printf(\" %d\", s);\n        printf(\"%d\", nums[k]);\n    }\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int cnt, s;\n    scanf(\"%d %d\", &cnt, &s);\n    int nums[cnt];\n    for (int i = 0; i < cnt; i++) scanf(\"%d\", &nums[i]);\n    place_separator(nums, cnt, s);\n    return 0;\n}"},
        ]
    },
]

# 006_parse_nested_parens (3 clauses: logic + run + main)
ADDITIONAL_PROGRAMS["006"] = [
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "nesting_depth",
             "code": "int nesting_depth(char *s) {\n    int d = 0, peak = 0;\n    for (int i = 0; s[i]; i++) {\n        if (s[i] == '(') d++;\n        else if (s[i] == ')') d--;\n        if (d > peak) peak = d;\n    }\n    return peak;\n}"},
            {"clause_id": "run",
             "code": "void run(void) {\n\n    char s[1000];\n    scanf(\"%s\", s);\n    printf(\"%d\\n\", nesting_depth(s));\n}"},
            {"clause_id": "main",
             "code": "int main() {\n    run();\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "peak_depth",
             "code": "int peak_depth(char *str) {\n    int level = 0, best = 0;\n    int i = 0;\n    while (str[i]) {\n        if (str[i] == '(') level++;\n        else if (str[i] == ')') level--;\n        if (level > best) best = level;\n        i++;\n    }\n    return best;\n}"},
            {"clause_id": "run",
             "code": "void run(void) {\n\n    char str[1000];\n    scanf(\"%s\", str);\n    printf(\"%d\\n\", peak_depth(str));\n}"},
            {"clause_id": "main",
             "code": "int main() {\n    run();\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "bracket_depth",
             "code": "int bracket_depth(char *buf) {\n    int cur = 0, top = 0;\n    for (int k = 0; buf[k]; k++) {\n        if (buf[k] == '(') cur++;\n        else if (buf[k] == ')') cur--;\n        if (cur > top) top = cur;\n    }\n    return top;\n}"},
            {"clause_id": "run",
             "code": "void run(void) {\n\n    char buf[1000];\n    scanf(\"%s\", buf);\n    printf(\"%d\\n\", bracket_depth(buf));\n}"},
            {"clause_id": "main",
             "code": "int main() {\n    run();\n    return 0;\n}"},
        ]
    },
]

# 007_filter_by_substring (2 clauses: logic + main)
ADDITIONAL_PROGRAMS["007"] = [
    {
        "includes": ["#include <stdio.h>", "#include <string.h>"],
        "clauses": [
            {"clause_id": "keep_containing",
             "code": "void keep_containing(char words[][100], int n, char *sub) {\n    int first = 1;\n    for (int i = 0; i < n; i++) {\n        if (strstr(words[i], sub)) {\n            if (!first) printf(\" \");\n            printf(\"%s\", words[i]);\n            first = 0;\n        }\n    }\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int n;\n    char sub[100];\n    scanf(\"%d %s\", &n, sub);\n    char words[n][100];\n    for (int i = 0; i < n; i++) scanf(\"%s\", words[i]);\n    keep_containing(words, n, sub);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>", "#include <string.h>"],
        "clauses": [
            {"clause_id": "select_with_substr",
             "code": "void select_with_substr(char items[][100], int cnt, char *needle) {\n    int idx = 0;\n    for (int i = 0; i < cnt; i++) {\n        if (strstr(items[i], needle) != NULL) {\n            if (idx > 0) printf(\" \");\n            printf(\"%s\", items[i]);\n            idx++;\n        }\n    }\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int cnt;\n    char needle[100];\n    scanf(\"%d %s\", &cnt, needle);\n    char items[cnt][100];\n    for (int i = 0; i < cnt; i++) scanf(\"%s\", items[i]);\n    select_with_substr(items, cnt, needle);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>", "#include <string.h>"],
        "clauses": [
            {"clause_id": "match_substring",
             "code": "void match_substring(char strs[][100], int sz, char *pat) {\n    int cnt = 0;\n    for (int i = 0; i < sz; i++) {\n        if (strstr(strs[i], pat)) {\n            if (cnt > 0) printf(\" \");\n            printf(\"%s\", strs[i]);\n            cnt++;\n        }\n    }\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int sz;\n    char pat[100];\n    scanf(\"%d %s\", &sz, pat);\n    char strs[sz][100];\n    for (int i = 0; i < sz; i++) scanf(\"%s\", strs[i]);\n    match_substring(strs, sz, pat);\n    return 0;\n}"},
        ]
    },
]

# 008_sum_product (3 clauses: sum + product + main)
ADDITIONAL_PROGRAMS["008"] = [
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "total_sum",
             "code": "int total_sum(int *v, int n) {\n    int s = 0;\n    for (int i = 0; i < n; i++) s += v[i];\n    return s;\n}"},
            {"clause_id": "total_product",
             "code": "int total_product(int *v, int n) {\n    int p = 1;\n    for (int i = 0; i < n; i++) p *= v[i];\n    return p;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int n;\n    scanf(\"%d\", &n);\n    int v[n];\n    for (int i = 0; i < n; i++) scanf(\"%d\", &v[i]);\n    printf(\"%d %d\\n\", total_sum(v, n), total_product(v, n));\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "accumulate",
             "code": "int accumulate(int *arr, int n) {\n    int s = 0;\n    int i = 0;\n    while (i < n) { s += arr[i]; i++; }\n    return s;\n}"},
            {"clause_id": "multiply_all",
             "code": "int multiply_all(int *arr, int n) {\n    int p = 1;\n    int i = 0;\n    while (i < n) { p *= arr[i]; i++; }\n    return p;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int n;\n    scanf(\"%d\", &n);\n    int arr[n];\n    for (int i = 0; i < n; i++) scanf(\"%d\", &arr[i]);\n    printf(\"%d %d\\n\", accumulate(arr, n), multiply_all(arr, n));\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "add_elements",
             "code": "int add_elements(int *nums, int sz) {\n    int total = 0;\n    for (int k = 0; k < sz; k++) total += nums[k];\n    return total;\n}"},
            {"clause_id": "product_elements",
             "code": "int product_elements(int *nums, int sz) {\n    int prod = 1;\n    for (int k = 0; k < sz; k++) prod *= nums[k];\n    return prod;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int sz;\n    scanf(\"%d\", &sz);\n    int nums[sz];\n    for (int i = 0; i < sz; i++) scanf(\"%d\", &nums[i]);\n    printf(\"%d %d\\n\", add_elements(nums, sz), product_elements(nums, sz));\n    return 0;\n}"},
        ]
    },
]

# 009_rolling_max (2 clauses: logic + main)
ADDITIONAL_PROGRAMS["009"] = [
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "running_peak",
             "code": "void running_peak(int *arr, int n) {\n    int peak = arr[0];\n    for (int i = 0; i < n; i++) {\n        if (arr[i] > peak) peak = arr[i];\n        printf(\"%d\", peak);\n        if (i < n - 1) printf(\" \");\n    }\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int n;\n    scanf(\"%d\", &n);\n    int arr[n];\n    for (int i = 0; i < n; i++) scanf(\"%d\", &arr[i]);\n    running_peak(arr, n);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "print_max_so_far",
             "code": "void print_max_so_far(int *vals, int sz) {\n    int best = vals[0];\n    int i = 0;\n    while (i < sz) {\n        if (vals[i] > best) best = vals[i];\n        if (i > 0) printf(\" \");\n        printf(\"%d\", best);\n        i++;\n    }\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int sz;\n    scanf(\"%d\", &sz);\n    int vals[sz];\n    for (int i = 0; i < sz; i++) scanf(\"%d\", &vals[i]);\n    print_max_so_far(vals, sz);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "seq_maximum",
             "code": "void seq_maximum(int *data, int len) {\n    int mx = data[0];\n    for (int k = 0; k < len; k++) {\n        if (data[k] > mx) mx = data[k];\n        printf(\"%d\", mx);\n        if (k < len - 1) printf(\" \");\n    }\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int len;\n    scanf(\"%d\", &len);\n    int data[len];\n    for (int i = 0; i < len; i++) scanf(\"%d\", &data[i]);\n    seq_maximum(data, len);\n    return 0;\n}"},
        ]
    },
]

# 010_make_palindrome (3 clauses: is_palindrome + make_palindrome + main)
ADDITIONAL_PROGRAMS["010"] = [
    {
        "includes": ["#include <stdio.h>", "#include <string.h>"],
        "clauses": [
            {"clause_id": "pal_check",
             "code": "int pal_check(char *s) {\n    int n = strlen(s);\n    for (int i = 0; i < n / 2; i++)\n        if (s[i] != s[n - 1 - i]) return 0;\n    return 1;\n}"},
            {"clause_id": "build_palindrome",
             "code": "void build_palindrome(char *s) {\n    int n = strlen(s);\n    for (int i = 0; i <= n; i++) {\n        char buf[2000];\n        strcpy(buf, s);\n        for (int j = n - i - 1; j >= 0; j--)\n            buf[n + (n - i - 1 - j)] = s[j];\n        buf[n + n - i] = '\\0';\n        if (pal_check(buf)) { printf(\"%s\\n\", buf); return; }\n    }\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    char s[1000];\n    scanf(\"%s\", s);\n    build_palindrome(s);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>", "#include <string.h>"],
        "clauses": [
            {"clause_id": "verify_palindrome",
             "code": "int verify_palindrome(char *w) {\n    int sz = strlen(w);\n    int lo = 0, hi = sz - 1;\n    while (lo < hi) {\n        if (w[lo] != w[hi]) return 0;\n        lo++; hi--;\n    }\n    return 1;\n}"},
            {"clause_id": "extend_to_palindrome",
             "code": "void extend_to_palindrome(char *w) {\n    int sz = strlen(w);\n    for (int i = 0; i <= sz; i++) {\n        char out[2000];\n        strcpy(out, w);\n        for (int j = sz - i - 1; j >= 0; j--)\n            out[sz + (sz - i - 1 - j)] = w[j];\n        out[sz + sz - i] = '\\0';\n        if (verify_palindrome(out)) { printf(\"%s\\n\", out); return; }\n    }\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    char w[1000];\n    scanf(\"%s\", w);\n    extend_to_palindrome(w);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>", "#include <string.h>"],
        "clauses": [
            {"clause_id": "is_pal",
             "code": "int is_pal(char *t) {\n    int n = strlen(t);\n    for (int k = 0; k < n / 2; k++)\n        if (t[k] != t[n - 1 - k]) return 0;\n    return 1;\n}"},
            {"clause_id": "shortest_palindrome",
             "code": "void shortest_palindrome(char *t) {\n    int n = strlen(t);\n    for (int i = 0; i <= n; i++) {\n        char tmp[2000];\n        strcpy(tmp, t);\n        for (int j = n - i - 1; j >= 0; j--)\n            tmp[n + (n - i - 1 - j)] = t[j];\n        tmp[n + n - i] = '\\0';\n        if (is_pal(tmp)) { printf(\"%s\\n\", tmp); return; }\n    }\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    char t[1000];\n    scanf(\"%s\", t);\n    shortest_palindrome(t);\n    return 0;\n}"},
        ]
    },
]

# 011_string_xor (3 clauses: xor_func + run + main)
ADDITIONAL_PROGRAMS["011"] = [
    {
        "includes": ["#include <stdio.h>", "#include <string.h>"],
        "clauses": [
            {"clause_id": "bitwise_str_xor",
             "code": "void bitwise_str_xor(char *x, char *y) {\n    int n = strlen(x);\n    for (int i = 0; i < n; i++)\n        printf(\"%c\", (x[i] == y[i]) ? '0' : '1');\n    printf(\"\\n\");\n}"},
            {"clause_id": "run",
             "code": "void run(void) {\n\n    char x[1000], y[1000];\n    scanf(\"%s %s\", x, y);\n    bitwise_str_xor(x, y);\n}"},
            {"clause_id": "main",
             "code": "int main() {\n    run();\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>", "#include <string.h>"],
        "clauses": [
            {"clause_id": "char_xor",
             "code": "void char_xor(char *p, char *q) {\n    int sz = strlen(p);\n    int i = 0;\n    while (i < sz) {\n        printf(\"%c\", (p[i] != q[i]) ? '1' : '0');\n        i++;\n    }\n    printf(\"\\n\");\n}"},
            {"clause_id": "run",
             "code": "void run(void) {\n\n    char p[1000], q[1000];\n    scanf(\"%s %s\", p, q);\n    char_xor(p, q);\n}"},
            {"clause_id": "main",
             "code": "int main() {\n    run();\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>", "#include <string.h>"],
        "clauses": [
            {"clause_id": "xor_bits",
             "code": "void xor_bits(char *u, char *v) {\n    for (int k = 0; u[k]; k++)\n        printf(\"%c\", (u[k] == v[k]) ? '0' : '1');\n    printf(\"\\n\");\n}"},
            {"clause_id": "run",
             "code": "void run(void) {\n\n    char u[1000], v[1000];\n    scanf(\"%s %s\", u, v);\n    xor_bits(u, v);\n}"},
            {"clause_id": "main",
             "code": "int main() {\n    run();\n    return 0;\n}"},
        ]
    },
]

# 012_longest (2 clauses: logic + main)
ADDITIONAL_PROGRAMS["012"] = [
    {
        "includes": ["#include <stdio.h>", "#include <string.h>"],
        "clauses": [
            {"clause_id": "get_longest_idx",
             "code": "int get_longest_idx(char words[][100], int n) {\n    int best = 0;\n    for (int i = 1; i < n; i++)\n        if (strlen(words[i]) > strlen(words[best])) best = i;\n    return best;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int n;\n    scanf(\"%d\", &n);\n    char words[n][100];\n    for (int i = 0; i < n; i++) scanf(\"%s\", words[i]);\n    printf(\"%s\\n\", words[get_longest_idx(words, n)]);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>", "#include <string.h>"],
        "clauses": [
            {"clause_id": "idx_of_max_len",
             "code": "int idx_of_max_len(char list[][100], int cnt) {\n    int best_i = 0;\n    int best_len = strlen(list[0]);\n    for (int i = 1; i < cnt; i++) {\n        int l = strlen(list[i]);\n        if (l > best_len) { best_len = l; best_i = i; }\n    }\n    return best_i;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int cnt;\n    scanf(\"%d\", &cnt);\n    char list[cnt][100];\n    for (int i = 0; i < cnt; i++) scanf(\"%s\", list[i]);\n    printf(\"%s\\n\", list[idx_of_max_len(list, cnt)]);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>", "#include <string.h>"],
        "clauses": [
            {"clause_id": "longest_str_pos",
             "code": "int longest_str_pos(char arr[][100], int sz) {\n    int pos = 0;\n    for (int i = 1; i < sz; i++)\n        if (strlen(arr[i]) > strlen(arr[pos])) pos = i;\n    return pos;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int sz;\n    scanf(\"%d\", &sz);\n    char arr[sz][100];\n    for (int i = 0; i < sz; i++) scanf(\"%s\", arr[i]);\n    printf(\"%s\\n\", arr[longest_str_pos(arr, sz)]);\n    return 0;\n}"},
        ]
    },
]

# 013_greatest_common_divisor (2 clauses: gcd + main)
ADDITIONAL_PROGRAMS["013"] = [
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "euclid_gcd",
             "code": "int euclid_gcd(int a, int b) {\n    while (b) { int t = a % b; a = b; b = t; }\n    return a;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int a, b;\n    scanf(\"%d %d\", &a, &b);\n    printf(\"%d\\n\", euclid_gcd(a, b));\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "find_gcd",
             "code": "int find_gcd(int x, int y) {\n    int r;\n    while (y != 0) { r = x % y; x = y; y = r; }\n    return x;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int x, y;\n    scanf(\"%d %d\", &x, &y);\n    printf(\"%d\\n\", find_gcd(x, y));\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "greatest_divisor",
             "code": "int greatest_divisor(int m, int n) {\n    while (n > 0) {\n        int rem = m % n;\n        m = n;\n        n = rem;\n    }\n    return m;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int m, n;\n    scanf(\"%d %d\", &m, &n);\n    printf(\"%d\\n\", greatest_divisor(m, n));\n    return 0;\n}"},
        ]
    },
]

# 014_all_prefixes (2 clauses: logic + main)
ADDITIONAL_PROGRAMS["014"] = [
    {
        "includes": ["#include <stdio.h>", "#include <string.h>"],
        "clauses": [
            {"clause_id": "show_prefixes",
             "code": "void show_prefixes(char *s) {\n    int n = strlen(s);\n    for (int i = 1; i <= n; i++) {\n        for (int j = 0; j < i; j++) printf(\"%c\", s[j]);\n        if (i < n) printf(\" \");\n    }\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    char s[1000];\n    scanf(\"%s\", s);\n    show_prefixes(s);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>", "#include <string.h>"],
        "clauses": [
            {"clause_id": "emit_prefixes",
             "code": "void emit_prefixes(char *str) {\n    int sz = strlen(str);\n    int i = 1;\n    while (i <= sz) {\n        for (int k = 0; k < i; k++) printf(\"%c\", str[k]);\n        if (i < sz) printf(\" \");\n        i++;\n    }\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    char str[1000];\n    scanf(\"%s\", str);\n    emit_prefixes(str);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>", "#include <string.h>"],
        "clauses": [
            {"clause_id": "list_prefixes",
             "code": "void list_prefixes(char *w) {\n    int n = strlen(w);\n    for (int len = 1; len <= n; len++) {\n        for (int p = 0; p < len; p++) printf(\"%c\", w[p]);\n        if (len < n) printf(\" \");\n    }\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    char w[1000];\n    scanf(\"%s\", w);\n    list_prefixes(w);\n    return 0;\n}"},
        ]
    },
]

# 015_string_sequence (3 clauses: logic + run + main)
ADDITIONAL_PROGRAMS["015"] = [
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "output_range",
             "code": "void output_range(int n) {\n    for (int i = 0; i < n; i++) {\n        if (i > 0) printf(\" \");\n        printf(\"%d\", i);\n    }\n    printf(\"\\n\");\n}"},
            {"clause_id": "run",
             "code": "void run(void) {\n\n    int n;\n    scanf(\"%d\", &n);\n    output_range(n);\n}"},
            {"clause_id": "main",
             "code": "int main() {\n    run();\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "count_up",
             "code": "void count_up(int top) {\n    int i = 0;\n    while (i < top) {\n        printf(\"%d\", i);\n        if (i < top - 1) printf(\" \");\n        i++;\n    }\n    printf(\"\\n\");\n}"},
            {"clause_id": "run",
             "code": "void run(void) {\n\n    int top;\n    scanf(\"%d\", &top);\n    count_up(top);\n}"},
            {"clause_id": "main",
             "code": "int main() {\n    run();\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "print_zero_to_n",
             "code": "void print_zero_to_n(int limit) {\n    for (int k = 0; k < limit; k++) {\n        printf(\"%d\", k);\n        if (k < limit - 1) printf(\" \");\n    }\n    printf(\"\\n\");\n}"},
            {"clause_id": "run",
             "code": "void run(void) {\n\n    int limit;\n    scanf(\"%d\", &limit);\n    print_zero_to_n(limit);\n}"},
            {"clause_id": "main",
             "code": "int main() {\n    run();\n    return 0;\n}"},
        ]
    },
]

# 016_count_distinct_characters (2 clauses: logic + main)
ADDITIONAL_PROGRAMS["016"] = [
    {
        "includes": ["#include <stdio.h>", "#include <ctype.h>"],
        "clauses": [
            {"clause_id": "distinct_count",
             "code": "int distinct_count(char *s) {\n    int seen[256] = {0}, n = 0;\n    for (int i = 0; s[i]; i++) {\n        int c = tolower((unsigned char)s[i]);\n        if (!seen[c]) { seen[c] = 1; n++; }\n    }\n    return n;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    char s[1000];\n    scanf(\"%s\", s);\n    printf(\"%d\\n\", distinct_count(s));\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>", "#include <ctype.h>"],
        "clauses": [
            {"clause_id": "count_unique_chars",
             "code": "int count_unique_chars(char *str) {\n    int table[256] = {0}, total = 0;\n    int i = 0;\n    while (str[i]) {\n        int c = tolower((unsigned char)str[i]);\n        if (!table[c]) { table[c] = 1; total++; }\n        i++;\n    }\n    return total;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    char str[1000];\n    scanf(\"%s\", str);\n    printf(\"%d\\n\", count_unique_chars(str));\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>", "#include <ctype.h>"],
        "clauses": [
            {"clause_id": "num_distinct",
             "code": "int num_distinct(char *w) {\n    int freq[256] = {0}, cnt = 0;\n    for (int k = 0; w[k]; k++) {\n        int c = tolower((unsigned char)w[k]);\n        if (!freq[c]) { freq[c] = 1; cnt++; }\n    }\n    return cnt;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    char w[1000];\n    scanf(\"%s\", w);\n    printf(\"%d\\n\", num_distinct(w));\n    return 0;\n}"},
        ]
    },
]

# 017_parse_music (2 clauses: logic + main)
ADDITIONAL_PROGRAMS["017"] = [
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "decode_notes",
             "code": "void decode_notes(char *s) {\n    int i = 0, first = 1;\n    while (s[i]) {\n        if (!first) printf(\" \");\n        first = 0;\n        if (s[i]=='o' && s[i+1]=='|' && s[i+2]=='|') { printf(\"4\"); i+=3; }\n        else if (s[i]=='o' && s[i+1]=='|') { printf(\"2\"); i+=2; }\n        else if (s[i]=='o') { printf(\"1\"); i++; }\n        else if (s[i]=='.' && s[i+1]=='|') { printf(\"1\"); i+=2; }\n        else { first=1; i++; }\n    }\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    char s[1000];\n    scanf(\"%[^\\n]\", s);\n    decode_notes(s);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "note_values",
             "code": "void note_values(char *str) {\n    int pos = 0, cnt = 0;\n    while (str[pos]) {\n        if (cnt > 0) printf(\" \");\n        if (str[pos]=='o' && str[pos+1]=='|' && str[pos+2]=='|') { printf(\"4\"); pos+=3; cnt++; }\n        else if (str[pos]=='o' && str[pos+1]=='|') { printf(\"2\"); pos+=2; cnt++; }\n        else if (str[pos]=='o') { printf(\"1\"); pos++; cnt++; }\n        else if (str[pos]=='.' && str[pos+1]=='|') { printf(\"1\"); pos+=2; cnt++; }\n        else pos++;\n    }\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    char str[1000];\n    scanf(\"%[^\\n]\", str);\n    note_values(str);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "read_beats",
             "code": "void read_beats(char *notation) {\n    int k = 0, first = 1;\n    while (notation[k]) {\n        if (!first) printf(\" \");\n        if (notation[k]=='o' && notation[k+1]=='|' && notation[k+2]=='|') { printf(\"4\"); k+=3; first=0; }\n        else if (notation[k]=='o' && notation[k+1]=='|') { printf(\"2\"); k+=2; first=0; }\n        else if (notation[k]=='o') { printf(\"1\"); k++; first=0; }\n        else if (notation[k]=='.' && notation[k+1]=='|') { printf(\"1\"); k+=2; first=0; }\n        else k++;\n    }\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    char notation[1000];\n    scanf(\"%[^\\n]\", notation);\n    read_beats(notation);\n    return 0;\n}"},
        ]
    },
]

# 018_how_many_times (2 clauses: logic + main)
ADDITIONAL_PROGRAMS["018"] = [
    {
        "includes": ["#include <stdio.h>", "#include <string.h>"],
        "clauses": [
            {"clause_id": "overlap_count",
             "code": "int overlap_count(char *hay, char *needle) {\n    int cnt = 0, nlen = strlen(needle);\n    for (int i = 0; hay[i]; i++) {\n        int ok = 1;\n        for (int j = 0; j < nlen; j++) { if (hay[i+j] != needle[j]) { ok=0; break; } }\n        if (ok) cnt++;\n    }\n    return cnt;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    char hay[1000], needle[1000];\n    scanf(\"%s %s\", hay, needle);\n    printf(\"%d\\n\", overlap_count(hay, needle));\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>", "#include <string.h>"],
        "clauses": [
            {"clause_id": "substr_count",
             "code": "int substr_count(char *s, char *p) {\n    int n = 0, pl = strlen(p);\n    int i = 0;\n    while (s[i]) {\n        int match = 1;\n        for (int k = 0; k < pl; k++) if (s[i+k] != p[k]) { match=0; break; }\n        if (match) n++;\n        i++;\n    }\n    return n;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    char s[1000], p[1000];\n    scanf(\"%s %s\", s, p);\n    printf(\"%d\\n\", substr_count(s, p));\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>", "#include <string.h>"],
        "clauses": [
            {"clause_id": "count_matches",
             "code": "int count_matches(char *text, char *pat) {\n    int res = 0, plen = strlen(pat);\n    for (int i = 0; text[i]; i++) {\n        int found = 1;\n        for (int j = 0; j < plen; j++) { if (text[i+j] != pat[j]) { found=0; break; } }\n        if (found) res++;\n    }\n    return res;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    char text[1000], pat[1000];\n    scanf(\"%s %s\", text, pat);\n    printf(\"%d\\n\", count_matches(text, pat));\n    return 0;\n}"},
        ]
    },
]

# 019_sort_numbers (3 clauses: word_to_val + sort_func + main)
ADDITIONAL_PROGRAMS["019"] = [
    {
        "includes": ["#include <stdio.h>", "#include <string.h>"],
        "clauses": [
            {"clause_id": "name_to_val",
             "code": "int name_to_val(char *w) {\n    if (!strcmp(w,\"zero\")) return 0; if (!strcmp(w,\"one\")) return 1;\n    if (!strcmp(w,\"two\")) return 2; if (!strcmp(w,\"three\")) return 3;\n    if (!strcmp(w,\"four\")) return 4; if (!strcmp(w,\"five\")) return 5;\n    if (!strcmp(w,\"six\")) return 6; if (!strcmp(w,\"seven\")) return 7;\n    if (!strcmp(w,\"eight\")) return 8; if (!strcmp(w,\"nine\")) return 9;\n    return -1;\n}"},
            {"clause_id": "sort_num_words",
             "code": "void sort_num_words(char *s) {\n    char ws[100][20]; int n=0;\n    char *tok = strtok(s, \" \");\n    while (tok) { strcpy(ws[n++], tok); tok = strtok(NULL, \" \"); }\n    for (int i=0;i<n-1;i++) for (int j=i+1;j<n;j++) if (name_to_val(ws[i])>name_to_val(ws[j])) { char t[20]; strcpy(t,ws[i]); strcpy(ws[i],ws[j]); strcpy(ws[j],t); }\n    for (int i=0;i<n;i++) { printf(\"%s\", ws[i]); if(i<n-1) printf(\" \"); }\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    char s[1000];\n    scanf(\"%[^\\n]\", s);\n    sort_num_words(s);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>", "#include <string.h>"],
        "clauses": [
            {"clause_id": "digit_name_order",
             "code": "int digit_name_order(char *w) {\n    char *names[] = {\"zero\",\"one\",\"two\",\"three\",\"four\",\"five\",\"six\",\"seven\",\"eight\",\"nine\"};\n    for (int i=0;i<10;i++) if (!strcmp(w, names[i])) return i;\n    return -1;\n}"},
            {"clause_id": "arrange_number_names",
             "code": "void arrange_number_names(char *input) {\n    char words[100][20]; int cnt=0;\n    char *t = strtok(input, \" \");\n    while (t) { strcpy(words[cnt++], t); t = strtok(NULL, \" \"); }\n    for (int i=0;i<cnt-1;i++) for (int j=i+1;j<cnt;j++) if (digit_name_order(words[i])>digit_name_order(words[j])) { char buf[20]; strcpy(buf,words[i]); strcpy(words[i],words[j]); strcpy(words[j],buf); }\n    for (int i=0;i<cnt;i++) { printf(\"%s\", words[i]); if(i<cnt-1) printf(\" \"); }\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    char input[1000];\n    scanf(\"%[^\\n]\", input);\n    arrange_number_names(input);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>", "#include <string.h>"],
        "clauses": [
            {"clause_id": "numword_rank",
             "code": "int numword_rank(char *w) {\n    if (!strcmp(w,\"zero\")) return 0; if (!strcmp(w,\"one\")) return 1;\n    if (!strcmp(w,\"two\")) return 2; if (!strcmp(w,\"three\")) return 3;\n    if (!strcmp(w,\"four\")) return 4; if (!strcmp(w,\"five\")) return 5;\n    if (!strcmp(w,\"six\")) return 6; if (!strcmp(w,\"seven\")) return 7;\n    if (!strcmp(w,\"eight\")) return 8; return 9;\n}"},
            {"clause_id": "sort_by_rank",
             "code": "void sort_by_rank(char *line) {\n    char toks[100][20]; int cnt=0;\n    char *p = strtok(line, \" \");\n    while (p) { strcpy(toks[cnt++], p); p = strtok(NULL, \" \"); }\n    for (int i=0;i<cnt-1;i++) for (int j=i+1;j<cnt;j++) if (numword_rank(toks[i])>numword_rank(toks[j])) { char tmp[20]; strcpy(tmp,toks[i]); strcpy(toks[i],toks[j]); strcpy(toks[j],tmp); }\n    for (int i=0;i<cnt;i++) { printf(\"%s\", toks[i]); if(i<cnt-1) printf(\" \"); }\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    char line[1000];\n    scanf(\"%[^\\n]\", line);\n    sort_by_rank(line);\n    return 0;\n}"},
        ]
    },
]

# 020_find_closest_elements (2 clauses: logic + main)
ADDITIONAL_PROGRAMS["020"] = [
    {
        "includes": ["#include <stdio.h>", "#include <math.h>"],
        "clauses": [
            {"clause_id": "closest_pair",
             "code": "void closest_pair(double *arr, int n) {\n    double best = 1e18;\n    int a=0, b=1;\n    for (int i=0;i<n-1;i++) for (int j=i+1;j<n;j++) { double d=fabs(arr[i]-arr[j]); if(d<best){best=d;a=i;b=j;} }\n    if(arr[a]<arr[b]) printf(\"%f %f\\n\",arr[a],arr[b]);\n    else printf(\"%f %f\\n\",arr[b],arr[a]);\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int n;\n    scanf(\"%d\", &n);\n    double arr[n];\n    for (int i=0;i<n;i++) scanf(\"%lf\",&arr[i]);\n    closest_pair(arr,n);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>", "#include <math.h>"],
        "clauses": [
            {"clause_id": "min_dist_pair",
             "code": "void min_dist_pair(double *v, int sz) {\n    double md = 1e18;\n    int p=0, q=1;\n    for (int i=0;i<sz-1;i++) for (int j=i+1;j<sz;j++) { double d=fabs(v[i]-v[j]); if(d<md){md=d;p=i;q=j;} }\n    double lo=v[p], hi=v[q];\n    if(lo>hi){double t=lo;lo=hi;hi=t;}\n    printf(\"%f %f\\n\",lo,hi);\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int sz;\n    scanf(\"%d\",&sz);\n    double v[sz];\n    for (int i=0;i<sz;i++) scanf(\"%lf\",&v[i]);\n    min_dist_pair(v,sz);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>", "#include <math.h>"],
        "clauses": [
            {"clause_id": "nearest_two",
             "code": "void nearest_two(double *nums, int cnt) {\n    double min_d = 1e18;\n    int x=0,y=1;\n    for (int i=0;i<cnt;i++) for (int j=i+1;j<cnt;j++) { double d=fabs(nums[i]-nums[j]); if(d<min_d){min_d=d;x=i;y=j;} }\n    if(nums[x]<=nums[y]) printf(\"%f %f\\n\",nums[x],nums[y]);\n    else printf(\"%f %f\\n\",nums[y],nums[x]);\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int cnt;\n    scanf(\"%d\",&cnt);\n    double nums[cnt];\n    for (int i=0;i<cnt;i++) scanf(\"%lf\",&nums[i]);\n    nearest_two(nums,cnt);\n    return 0;\n}"},
        ]
    },
]

# 021_rescale_to_unit (3 clauses: logic + run + main)
ADDITIONAL_PROGRAMS["021"] = [
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "unit_scale",
             "code": "void unit_scale(double *arr, int n) {\n    double lo=arr[0], hi=arr[0];\n    for (int i=1;i<n;i++){if(arr[i]<lo)lo=arr[i];if(arr[i]>hi)hi=arr[i];}\n    double r=hi-lo;\n    for (int i=0;i<n;i++){printf(\"%f\",(arr[i]-lo)/r);if(i<n-1)printf(\" \");}\n    printf(\"\\n\");\n}"},
            {"clause_id": "run",
             "code": "void run(void) {\n\n    int n;\n    scanf(\"%d\",&n);\n    double arr[n];\n    for (int i=0;i<n;i++) scanf(\"%lf\",&arr[i]);\n    unit_scale(arr,n);\n}"},
            {"clause_id": "main",
             "code": "int main() {\n    run();\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "minmax_scale",
             "code": "void minmax_scale(double *v, int cnt) {\n    double mn=v[0], mx=v[0];\n    for (int i=1;i<cnt;i++){if(v[i]<mn)mn=v[i];if(v[i]>mx)mx=v[i];}\n    double span=mx-mn;\n    for (int i=0;i<cnt;i++){printf(\"%f\",(v[i]-mn)/span);if(i<cnt-1)printf(\" \");}\n    printf(\"\\n\");\n}"},
            {"clause_id": "run",
             "code": "void run(void) {\n\n    int cnt;\n    scanf(\"%d\",&cnt);\n    double v[cnt];\n    for (int i=0;i<cnt;i++) scanf(\"%lf\",&v[i]);\n    minmax_scale(v,cnt);\n}"},
            {"clause_id": "main",
             "code": "int main() {\n    run();\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "normalize_range",
             "code": "void normalize_range(double *data, int sz) {\n    double a=data[0], b=data[0];\n    for (int i=1;i<sz;i++){if(data[i]<a)a=data[i];if(data[i]>b)b=data[i];}\n    double d=b-a;\n    for (int i=0;i<sz;i++){printf(\"%f\",(data[i]-a)/d);if(i<sz-1)printf(\" \");}\n    printf(\"\\n\");\n}"},
            {"clause_id": "run",
             "code": "void run(void) {\n\n    int sz;\n    scanf(\"%d\",&sz);\n    double data[sz];\n    for (int i=0;i<sz;i++) scanf(\"%lf\",&data[i]);\n    normalize_range(data,sz);\n}"},
            {"clause_id": "main",
             "code": "int main() {\n    run();\n    return 0;\n}"},
        ]
    },
]

# 022_filter_integers (2 clauses: logic + main)
ADDITIONAL_PROGRAMS["022"] = [
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "keep_integers",
             "code": "void keep_integers(char strs[][100], int n) {\n    int first=1;\n    for (int i=0;i<n;i++) {\n        int ok=1;\n        for (int j=0;strs[i][j];j++) if((strs[i][j]<'0'||strs[i][j]>'9')&&strs[i][j]!='-'){ok=0;break;}\n        if(ok&&strs[i][0]){if(!first)printf(\" \");printf(\"%s\",strs[i]);first=0;}\n    }\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int n;\n    scanf(\"%d\",&n);\n    char strs[n][100];\n    for (int i=0;i<n;i++) scanf(\"%s\",strs[i]);\n    keep_integers(strs,n);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "select_ints",
             "code": "void select_ints(char items[][100], int cnt) {\n    int found=0;\n    for (int i=0;i<cnt;i++) {\n        int valid=1;\n        for (int j=0;items[i][j];j++) if((items[i][j]<'0'||items[i][j]>'9')&&items[i][j]!='-'){valid=0;break;}\n        if(valid&&items[i][0]){if(found>0)printf(\" \");printf(\"%s\",items[i]);found++;}\n    }\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int cnt;\n    scanf(\"%d\",&cnt);\n    char items[cnt][100];\n    for (int i=0;i<cnt;i++) scanf(\"%s\",items[i]);\n    select_ints(items,cnt);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "extract_ints",
             "code": "void extract_ints(char ws[][100], int sz) {\n    int cnt=0;\n    for (int i=0;i<sz;i++) {\n        int is_int=1;\n        for (int j=0;ws[i][j];j++) if((ws[i][j]<'0'||ws[i][j]>'9')&&ws[i][j]!='-'){is_int=0;break;}\n        if(is_int&&ws[i][0]){if(cnt>0)printf(\" \");printf(\"%s\",ws[i]);cnt++;}\n    }\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int sz;\n    scanf(\"%d\",&sz);\n    char ws[sz][100];\n    for (int i=0;i<sz;i++) scanf(\"%s\",ws[i]);\n    extract_ints(ws,sz);\n    return 0;\n}"},
        ]
    },
]

# 023_strlen (2 clauses: logic + main)
ADDITIONAL_PROGRAMS["023"] = [
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "char_count",
             "code": "int char_count(char *s) {\n    int n=0;\n    while(s[n]) n++;\n    return n;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    char s[1000];\n    scanf(\"%s\",s);\n    printf(\"%d\\n\",char_count(s));\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "string_size",
             "code": "int string_size(char *str) {\n    int sz=0;\n    while(str[sz]!=0) sz++;\n    return sz;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    char str[1000];\n    scanf(\"%s\",str);\n    printf(\"%d\\n\",string_size(str));\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "measure_str",
             "code": "int measure_str(char *w) {\n    int k=0;\n    while(w[k]!='\\0') k++;\n    return k;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    char w[1000];\n    scanf(\"%s\",w);\n    printf(\"%d\\n\",measure_str(w));\n    return 0;\n}"},
        ]
    },
]

# 024_largest_divisor (2 clauses: logic + main)
ADDITIONAL_PROGRAMS["024"] = [
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "top_divisor",
             "code": "int top_divisor(int n) {\n    for (int i=n/2;i>=1;i--) if(n%i==0) return i;\n    return 1;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int n;\n    scanf(\"%d\",&n);\n    printf(\"%d\\n\",top_divisor(n));\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "max_factor",
             "code": "int max_factor(int num) {\n    int i=num/2;\n    while(i>0){if(num%i==0)return i;i--;}\n    return 1;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int num;\n    scanf(\"%d\",&num);\n    printf(\"%d\\n\",max_factor(num));\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "biggest_divisor",
             "code": "int biggest_divisor(int x) {\n    for (int d=x-1;d>=1;d--) if(x%d==0) return d;\n    return 1;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int x;\n    scanf(\"%d\",&x);\n    printf(\"%d\\n\",biggest_divisor(x));\n    return 0;\n}"},
        ]
    },
]

# 025_factorize (2 clauses: logic + main)
ADDITIONAL_PROGRAMS["025"] = [
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "prime_factors",
             "code": "void prime_factors(int n) {\n    int first=1;\n    for (int i=2;i<=n;i++) while(n%i==0){if(!first)printf(\" \");printf(\"%d\",i);first=0;n/=i;}\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int n;\n    scanf(\"%d\",&n);\n    prime_factors(n);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "factor_list",
             "code": "void factor_list(int num) {\n    int cnt=0;\n    for (int d=2;d<=num;d++) while(num%d==0){if(cnt>0)printf(\" \");printf(\"%d\",d);cnt++;num/=d;}\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int num;\n    scanf(\"%d\",&num);\n    factor_list(num);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "decompose",
             "code": "void decompose(int v) {\n    int printed=0;\n    int f=2;\n    while(f<=v){while(v%f==0){if(printed)printf(\" \");printf(\"%d\",f);printed=1;v/=f;}f++;}\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int v;\n    scanf(\"%d\",&v);\n    decompose(v);\n    return 0;\n}"},
        ]
    },
]

# 026_remove_duplicates (2 clauses: logic + main)
ADDITIONAL_PROGRAMS["026"] = [
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "dedup",
             "code": "void dedup(int *arr, int n) {\n    int seen[1000],cnt=0;\n    for (int i=0;i<n;i++){int f=0;for(int j=0;j<cnt;j++)if(seen[j]==arr[i]){f=1;break;}if(!f)seen[cnt++]=arr[i];}\n    for (int i=0;i<cnt;i++){printf(\"%d\",seen[i]);if(i<cnt-1)printf(\" \");}\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int n;\n    scanf(\"%d\",&n);\n    int arr[n];\n    for(int i=0;i<n;i++) scanf(\"%d\",&arr[i]);\n    dedup(arr,n);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "filter_seen",
             "code": "void filter_seen(int *nums, int sz) {\n    int buf[1000],cnt=0;\n    for (int i=0;i<sz;i++){int dup=0;for(int k=0;k<cnt;k++)if(buf[k]==nums[i]){dup=1;break;}if(!dup)buf[cnt++]=nums[i];}\n    for (int i=0;i<cnt;i++){if(i>0)printf(\" \");printf(\"%d\",buf[i]);}\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int sz;\n    scanf(\"%d\",&sz);\n    int nums[sz];\n    for(int i=0;i<sz;i++) scanf(\"%d\",&nums[i]);\n    filter_seen(nums,sz);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "no_repeats",
             "code": "void no_repeats(int *data, int len) {\n    int out[1000],n=0;\n    int i=0;\n    while(i<len){int present=0;for(int k=0;k<n;k++)if(out[k]==data[i]){present=1;break;}if(!present)out[n++]=data[i];i++;}\n    for(int i=0;i<n;i++){if(i)printf(\" \");printf(\"%d\",out[i]);}\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int len;\n    scanf(\"%d\",&len);\n    int data[len];\n    for(int i=0;i<len;i++) scanf(\"%d\",&data[i]);\n    no_repeats(data,len);\n    return 0;\n}"},
        ]
    },
]

# 027_flip_case (3 clauses: logic + run + main)
ADDITIONAL_PROGRAMS["027"] = [
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "invert_case",
             "code": "void invert_case(char *s) {\n    for(int i=0;s[i];i++){if(s[i]>='a'&&s[i]<='z')printf(\"%c\",s[i]-32);else if(s[i]>='A'&&s[i]<='Z')printf(\"%c\",s[i]+32);else printf(\"%c\",s[i]);}\n    printf(\"\\n\");\n}"},
            {"clause_id": "run",
             "code": "void run(void) {\n\n    char s[1000];\n    scanf(\"%s\",s);\n    invert_case(s);\n}"},
            {"clause_id": "main",
             "code": "int main() {\n    run();\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "toggle_case",
             "code": "void toggle_case(char *str) {\n    int i=0;\n    while(str[i]){char c=str[i];if(c>='a'&&c<='z')printf(\"%c\",c-32);else if(c>='A'&&c<='Z')printf(\"%c\",c+32);else printf(\"%c\",c);i++;}\n    printf(\"\\n\");\n}"},
            {"clause_id": "run",
             "code": "void run(void) {\n\n    char str[1000];\n    scanf(\"%s\",str);\n    toggle_case(str);\n}"},
            {"clause_id": "main",
             "code": "int main() {\n    run();\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "switch_case",
             "code": "void switch_case(char *w) {\n    for(int k=0;w[k];k++){if(w[k]>='a'&&w[k]<='z')putchar(w[k]-32);else if(w[k]>='A'&&w[k]<='Z')putchar(w[k]+32);else putchar(w[k]);}\n    putchar('\\n');\n}"},
            {"clause_id": "run",
             "code": "void run(void) {\n\n    char w[1000];\n    scanf(\"%s\",w);\n    switch_case(w);\n}"},
            {"clause_id": "main",
             "code": "int main() {\n    run();\n    return 0;\n}"},
        ]
    },
]

# 028_concatenate (3 clauses: logic + run + main)
ADDITIONAL_PROGRAMS["028"] = [
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "join_all",
             "code": "void join_all(char strs[][100], int n) {\n    for(int i=0;i<n;i++) printf(\"%s\",strs[i]);\n    printf(\"\\n\");\n}"},
            {"clause_id": "run",
             "code": "void run(void) {\n\n    int n;\n    scanf(\"%d\",&n);\n    char strs[n][100];\n    for(int i=0;i<n;i++) scanf(\"%s\",strs[i]);\n    join_all(strs,n);\n}"},
            {"clause_id": "main",
             "code": "int main() {\n    run();\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "append_all",
             "code": "void append_all(char words[][100], int cnt) {\n    int i=0;\n    while(i<cnt){printf(\"%s\",words[i]);i++;}\n    printf(\"\\n\");\n}"},
            {"clause_id": "run",
             "code": "void run(void) {\n\n    int cnt;\n    scanf(\"%d\",&cnt);\n    char words[cnt][100];\n    for(int i=0;i<cnt;i++) scanf(\"%s\",words[i]);\n    append_all(words,cnt);\n}"},
            {"clause_id": "main",
             "code": "int main() {\n    run();\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "merge_strings",
             "code": "void merge_strings(char ws[][100], int sz) {\n    for(int k=0;k<sz;k++) printf(\"%s\",ws[k]);\n    printf(\"\\n\");\n}"},
            {"clause_id": "run",
             "code": "void run(void) {\n\n    int sz;\n    scanf(\"%d\",&sz);\n    char ws[sz][100];\n    for(int i=0;i<sz;i++) scanf(\"%s\",ws[i]);\n    merge_strings(ws,sz);\n}"},
            {"clause_id": "main",
             "code": "int main() {\n    run();\n    return 0;\n}"},
        ]
    },
]

# 029_filter_by_prefix (3 clauses: logic + run + main)
ADDITIONAL_PROGRAMS["029"] = [
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "starts_with_prefix",
             "code": "void starts_with_prefix(char strs[][100], int n, char *pre) {\n    int plen=0;while(pre[plen])plen++;\n    int first=1;\n    for(int i=0;i<n;i++){int ok=1;for(int j=0;j<plen;j++)if(strs[i][j]!=pre[j]){ok=0;break;}if(ok){if(!first)printf(\" \");printf(\"%s\",strs[i]);first=0;}}\n    printf(\"\\n\");\n}"},
            {"clause_id": "run",
             "code": "void run(void) {\n\n    int n;\n    char pre[100];\n    scanf(\"%d %s\",&n,pre);\n    char strs[n][100];\n    for(int i=0;i<n;i++) scanf(\"%s\",strs[i]);\n    starts_with_prefix(strs,n,pre);\n}"},
            {"clause_id": "main",
             "code": "int main() {\n    run();\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "has_prefix",
             "code": "void has_prefix(char ws[][100], int cnt, char *pfx) {\n    int pl=0;while(pfx[pl])pl++;\n    int found=0;\n    for(int i=0;i<cnt;i++){int m=1;for(int j=0;j<pl;j++)if(ws[i][j]!=pfx[j]){m=0;break;}if(m){if(found>0)printf(\" \");printf(\"%s\",ws[i]);found++;}}\n    printf(\"\\n\");\n}"},
            {"clause_id": "run",
             "code": "void run(void) {\n\n    int cnt;\n    char pfx[100];\n    scanf(\"%d %s\",&cnt,pfx);\n    char ws[cnt][100];\n    for(int i=0;i<cnt;i++) scanf(\"%s\",ws[i]);\n    has_prefix(ws,cnt,pfx);\n}"},
            {"clause_id": "main",
             "code": "int main() {\n    run();\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "prefix_match",
             "code": "void prefix_match(char arr[][100], int sz, char *pfx) {\n    int pl=0;while(pfx[pl])pl++;\n    int cnt=0;\n    for(int i=0;i<sz;i++){int ok=1;for(int k=0;k<pl;k++)if(arr[i][k]!=pfx[k]){ok=0;break;}if(ok){if(cnt)printf(\" \");printf(\"%s\",arr[i]);cnt++;}}\n    printf(\"\\n\");\n}"},
            {"clause_id": "run",
             "code": "void run(void) {\n\n    int sz;\n    char pfx[100];\n    scanf(\"%d %s\",&sz,pfx);\n    char arr[sz][100];\n    for(int i=0;i<sz;i++) scanf(\"%s\",arr[i]);\n    prefix_match(arr,sz,pfx);\n}"},
            {"clause_id": "main",
             "code": "int main() {\n    run();\n    return 0;\n}"},
        ]
    },
]

# 030_get_positive (2 clauses: logic + main)
ADDITIONAL_PROGRAMS["030"] = [
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "positive_vals",
             "code": "void positive_vals(int *arr, int n) {\n    int first=1;\n    for(int i=0;i<n;i++)if(arr[i]>0){if(!first)printf(\" \");printf(\"%d\",arr[i]);first=0;}\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int n;\n    scanf(\"%d\",&n);\n    int arr[n];\n    for(int i=0;i<n;i++) scanf(\"%d\",&arr[i]);\n    positive_vals(arr,n);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "select_positive",
             "code": "void select_positive(int *v, int sz) {\n    int cnt=0;\n    for(int i=0;i<sz;i++)if(v[i]>0){if(cnt)printf(\" \");printf(\"%d\",v[i]);cnt++;}\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int sz;\n    scanf(\"%d\",&sz);\n    int v[sz];\n    for(int i=0;i<sz;i++) scanf(\"%d\",&v[i]);\n    select_positive(v,sz);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "above_zero",
             "code": "void above_zero(int *nums, int len) {\n    int p=0;\n    for(int k=0;k<len;k++)if(nums[k]>0){if(p)printf(\" \");printf(\"%d\",nums[k]);p++;}\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int len;\n    scanf(\"%d\",&len);\n    int nums[len];\n    for(int i=0;i<len;i++) scanf(\"%d\",&nums[i]);\n    above_zero(nums,len);\n    return 0;\n}"},
        ]
    },
]

# 031_is_prime (2 clauses: logic + main)
ADDITIONAL_PROGRAMS["031"] = [
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "prime_test",
             "code": "int prime_test(int n) {\n    if(n<2) return 0;\n    for(int i=2;i*i<=n;i++) if(n%i==0) return 0;\n    return 1;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int n;\n    scanf(\"%d\",&n);\n    printf(\"%d\\n\",prime_test(n));\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "is_prime_num",
             "code": "int is_prime_num(int v) {\n    if(v<=1) return 0;\n    int d=2;\n    while(d*d<=v){if(v%d==0)return 0;d++;}\n    return 1;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int v;\n    scanf(\"%d\",&v);\n    printf(\"%d\\n\",is_prime_num(v));\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "test_primality",
             "code": "int test_primality(int x) {\n    if(x<2) return 0;\n    for(int k=2;(long long)k*k<=x;k++) if(x%k==0) return 0;\n    return 1;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int x;\n    scanf(\"%d\",&x);\n    printf(\"%d\\n\",test_primality(x));\n    return 0;\n}"},
        ]
    },
]

# 033_sort_third (2 clauses: logic + main)
ADDITIONAL_PROGRAMS["033"] = [
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "order_thirds",
             "code": "void order_thirds(int *arr, int n) {\n    for(int i=0;i<n;i+=3) for(int j=i+3;j<n;j+=3) if(arr[i]>arr[j]){int t=arr[i];arr[i]=arr[j];arr[j]=t;}\n    for(int i=0;i<n;i++){printf(\"%d\",arr[i]);if(i<n-1)printf(\" \");}\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int n;\n    scanf(\"%d\",&n);\n    int arr[n];\n    for(int i=0;i<n;i++) scanf(\"%d\",&arr[i]);\n    order_thirds(arr,n);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "sort_step3",
             "code": "void sort_step3(int *nums, int cnt) {\n    for(int i=0;i<cnt;i+=3) for(int j=i+3;j<cnt;j+=3) if(nums[i]>nums[j]){int tmp=nums[i];nums[i]=nums[j];nums[j]=tmp;}\n    for(int i=0;i<cnt;i++){if(i)printf(\" \");printf(\"%d\",nums[i]);}\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int cnt;\n    scanf(\"%d\",&cnt);\n    int nums[cnt];\n    for(int i=0;i<cnt;i++) scanf(\"%d\",&nums[i]);\n    sort_step3(nums,cnt);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "sort_multiples_of_3",
             "code": "void sort_multiples_of_3(int *data, int sz) {\n    for(int a=0;a<sz;a+=3) for(int b=a+3;b<sz;b+=3) if(data[a]>data[b]){int t=data[a];data[a]=data[b];data[b]=t;}\n    for(int i=0;i<sz;i++){printf(\"%d\",data[i]);if(i<sz-1)printf(\" \");}\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int sz;\n    scanf(\"%d\",&sz);\n    int data[sz];\n    for(int i=0;i<sz;i++) scanf(\"%d\",&data[i]);\n    sort_multiples_of_3(data,sz);\n    return 0;\n}"},
        ]
    },
]

# 034_unique (2 clauses: logic + main)
ADDITIONAL_PROGRAMS["034"] = [
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "sorted_unique",
             "code": "void sorted_unique(int *arr, int n) {\n    int res[1000],cnt=0;\n    for(int i=0;i<n;i++){int f=0;for(int j=0;j<cnt;j++)if(res[j]==arr[i]){f=1;break;}if(!f)res[cnt++]=arr[i];}\n    for(int i=0;i<cnt-1;i++) for(int j=i+1;j<cnt;j++) if(res[i]>res[j]){int t=res[i];res[i]=res[j];res[j]=t;}\n    for(int i=0;i<cnt;i++){printf(\"%d\",res[i]);if(i<cnt-1)printf(\" \");}\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int n;\n    scanf(\"%d\",&n);\n    int arr[n];\n    for(int i=0;i<n;i++) scanf(\"%d\",&arr[i]);\n    sorted_unique(arr,n);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "dedup_sorted",
             "code": "void dedup_sorted(int *vals, int sz) {\n    int out[1000],n=0;\n    for(int i=0;i<sz;i++){int dup=0;for(int k=0;k<n;k++)if(out[k]==vals[i]){dup=1;break;}if(!dup)out[n++]=vals[i];}\n    for(int i=0;i<n-1;i++) for(int j=i+1;j<n;j++) if(out[i]>out[j]){int t=out[i];out[i]=out[j];out[j]=t;}\n    for(int i=0;i<n;i++){if(i)printf(\" \");printf(\"%d\",out[i]);}\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int sz;\n    scanf(\"%d\",&sz);\n    int vals[sz];\n    for(int i=0;i<sz;i++) scanf(\"%d\",&vals[i]);\n    dedup_sorted(vals,sz);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "unique_asc",
             "code": "void unique_asc(int *data, int len) {\n    int buf[1000],cnt=0;\n    for(int i=0;i<len;i++){int found=0;for(int k=0;k<cnt;k++)if(buf[k]==data[i]){found=1;break;}if(!found)buf[cnt++]=data[i];}\n    for(int i=0;i<cnt-1;i++) for(int j=i+1;j<cnt;j++) if(buf[i]>buf[j]){int tmp=buf[i];buf[i]=buf[j];buf[j]=tmp;}\n    for(int i=0;i<cnt;i++){printf(\"%d\",buf[i]);if(i<cnt-1)printf(\" \");}\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int len;\n    scanf(\"%d\",&len);\n    int data[len];\n    for(int i=0;i<len;i++) scanf(\"%d\",&data[i]);\n    unique_asc(data,len);\n    return 0;\n}"},
        ]
    },
]

# 035_max_element (2 clauses: logic + main)
ADDITIONAL_PROGRAMS["035"] = [
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "array_max",
             "code": "int array_max(int *arr, int n) {\n    int m=arr[0];\n    for(int i=1;i<n;i++) if(arr[i]>m) m=arr[i];\n    return m;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int n;\n    scanf(\"%d\",&n);\n    int arr[n];\n    for(int i=0;i<n;i++) scanf(\"%d\",&arr[i]);\n    printf(\"%d\\n\",array_max(arr,n));\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "get_max",
             "code": "int get_max(int *v, int sz) {\n    int best=v[0];\n    int k=1;\n    while(k<sz){if(v[k]>best)best=v[k];k++;}\n    return best;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int sz;\n    scanf(\"%d\",&sz);\n    int v[sz];\n    for(int i=0;i<sz;i++) scanf(\"%d\",&v[i]);\n    printf(\"%d\\n\",get_max(v,sz));\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "peak_value",
             "code": "int peak_value(int *nums, int cnt) {\n    int high=nums[0];\n    for(int i=1;i<cnt;i++) if(nums[i]>high) high=nums[i];\n    return high;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int cnt;\n    scanf(\"%d\",&cnt);\n    int nums[cnt];\n    for(int i=0;i<cnt;i++) scanf(\"%d\",&nums[i]);\n    printf(\"%d\\n\",peak_value(nums,cnt));\n    return 0;\n}"},
        ]
    },
]

# 036_fizz_buzz (2 clauses: logic + main)
ADDITIONAL_PROGRAMS["036"] = [
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "count_digit7",
             "code": "int count_digit7(int n) {\n    int res=0;\n    for(int i=1;i<n;i++) if(i%11==0||i%13==0){int t=i;while(t>0){if(t%10==7)res++;t/=10;}}\n    return res;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int n;\n    scanf(\"%d\",&n);\n    printf(\"%d\\n\",count_digit7(n));\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "sevens_in_multiples",
             "code": "int sevens_in_multiples(int lim) {\n    int cnt=0;\n    int i=1;\n    while(i<lim){if(i%11==0||i%13==0){int v=i;while(v){if(v%10==7)cnt++;v/=10;}}i++;}\n    return cnt;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int lim;\n    scanf(\"%d\",&lim);\n    printf(\"%d\\n\",sevens_in_multiples(lim));\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "digit7_count",
             "code": "int digit7_count(int bound) {\n    int total=0;\n    for(int k=1;k<bound;k++) if(k%11==0||k%13==0){int num=k;do{if(num%10==7)total++;num/=10;}while(num);}\n    return total;\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int bound;\n    scanf(\"%d\",&bound);\n    printf(\"%d\\n\",digit7_count(bound));\n    return 0;\n}"},
        ]
    },
]

# 037_sort_even (2 clauses: logic + main)
ADDITIONAL_PROGRAMS["037"] = [
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "sort_even_indices",
             "code": "void sort_even_indices(int *arr, int n) {\n    for(int i=0;i<n;i+=2) for(int j=i+2;j<n;j+=2) if(arr[i]>arr[j]){int t=arr[i];arr[i]=arr[j];arr[j]=t;}\n    for(int i=0;i<n;i++){printf(\"%d\",arr[i]);if(i<n-1)printf(\" \");}\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int n;\n    scanf(\"%d\",&n);\n    int arr[n];\n    for(int i=0;i<n;i++) scanf(\"%d\",&arr[i]);\n    sort_even_indices(arr,n);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "order_even_pos",
             "code": "void order_even_pos(int *v, int sz) {\n    for(int i=0;i<sz;i+=2) for(int j=i+2;j<sz;j+=2) if(v[i]>v[j]){int t=v[i];v[i]=v[j];v[j]=t;}\n    for(int i=0;i<sz;i++){if(i)printf(\" \");printf(\"%d\",v[i]);}\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int sz;\n    scanf(\"%d\",&sz);\n    int v[sz];\n    for(int i=0;i<sz;i++) scanf(\"%d\",&v[i]);\n    order_even_pos(v,sz);\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "sort_even_slots",
             "code": "void sort_even_slots(int *nums, int cnt) {\n    for(int a=0;a<cnt;a+=2) for(int b=a+2;b<cnt;b+=2) if(nums[a]>nums[b]){int tmp=nums[a];nums[a]=nums[b];nums[b]=tmp;}\n    for(int i=0;i<cnt;i++){printf(\"%d\",nums[i]);if(i<cnt-1)printf(\" \");}\n    printf(\"\\n\");\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int cnt;\n    scanf(\"%d\",&cnt);\n    int nums[cnt];\n    for(int i=0;i<cnt;i++) scanf(\"%d\",&nums[i]);\n    sort_even_slots(nums,cnt);\n    return 0;\n}"},
        ]
    },
]

# 039_prime_fib (3 clauses: is_prime + prime_fib + main)
ADDITIONAL_PROGRAMS["039"] = [
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "primality",
             "code": "int primality(int n) {\n    if(n<2) return 0;\n    for(int i=2;i*i<=n;i++) if(n%i==0) return 0;\n    return 1;\n}"},
            {"clause_id": "nth_prime_fib",
             "code": "int nth_prime_fib(int n) {\n    int a=1,b=2,cnt=0;\n    while(1){if(primality(a)){cnt++;if(cnt==n)return a;}int tmp=a+b;a=b;b=tmp;}\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int n;\n    scanf(\"%d\",&n);\n    printf(\"%d\\n\",nth_prime_fib(n));\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "is_prime_fib",
             "code": "int is_prime_fib(int v) {\n    if(v<=1) return 0;\n    int d=2;\n    while(d*d<=v){if(v%d==0)return 0;d++;}\n    return 1;\n}"},
            {"clause_id": "prime_fibonacci",
             "code": "int prime_fibonacci(int target) {\n    int x=1,y=2,found=0;\n    while(1){if(is_prime_fib(x)){found++;if(found==target)return x;}int nxt=x+y;x=y;y=nxt;}\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int target;\n    scanf(\"%d\",&target);\n    printf(\"%d\\n\",prime_fibonacci(target));\n    return 0;\n}"},
        ]
    },
    {
        "includes": ["#include <stdio.h>"],
        "clauses": [
            {"clause_id": "prime_check",
             "code": "int prime_check(int num) {\n    if(num<2) return 0;\n    for(int k=2;(long long)k*k<=num;k++) if(num%k==0) return 0;\n    return 1;\n}"},
            {"clause_id": "get_prime_fib",
             "code": "int get_prime_fib(int idx) {\n    int p=1,q=2,count=0;\n    while(1){if(prime_check(p)){count++;if(count==idx)return p;}int r=p+q;p=q;q=r;}\n}"},
            {"clause_id": "main",
             "code": "int main(void) {\n    int idx;\n    scanf(\"%d\",&idx);\n    printf(\"%d\\n\",get_prime_fib(idx));\n    return 0;\n}"},
        ]
    },
]

# ============================================================
# FORMAT-B PROGRAMS (040-059): All 5 programs from scratch
# The existing flat clauses become prog1; prog2-prog5 are new
# ============================================================

FORMAT_B_PROGRAMS = {}

# 040_triples_sum_to_zero (2 clauses: logic + main)
FORMAT_B_PROGRAMS["040"] = {
    "includes": ["#include <stdio.h>"],
    "clause_names": ["triples_sum_to_zero", "main"],
    "programs": [
        # prog1: taken directly from existing flat clauses at write time
        None,
        # prog2
        [{"clause_id": "three_sum_zero",
          "code": "int three_sum_zero(int *arr, int n) {\n    for(int i=0;i<n-2;i++) for(int j=i+1;j<n-1;j++) for(int k=j+1;k<n;k++) if(arr[i]+arr[j]+arr[k]==0) return 1;\n    return 0;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int n;\n    scanf(\"%d\",&n);\n    int arr[n];\n    for(int i=0;i<n;i++) scanf(\"%d\",&arr[i]);\n    printf(\"%s\\n\",three_sum_zero(arr,n)?\"True\":\"False\");\n    return 0;\n}"}],
        # prog3
        [{"clause_id": "triplet_sums_zero",
          "code": "int triplet_sums_zero(int *v, int n) {\n    int i=0;\n    while(i<n-2){int j=i+1;while(j<n-1){int k=j+1;while(k<n){if(v[i]+v[j]+v[k]==0)return 1;k++;}j++;}i++;}\n    return 0;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int n;\n    scanf(\"%d\",&n);\n    int v[n];\n    for(int i=0;i<n;i++) scanf(\"%d\",&v[i]);\n    printf(\"%s\\n\",triplet_sums_zero(v,n)?\"True\":\"False\");\n    return 0;\n}"}],
        # prog4
        [{"clause_id": "any_triple_zero",
          "code": "int any_triple_zero(int *a, int n) {\n    for(int p=0;p<n;p++) for(int q=p+1;q<n;q++) for(int r=q+1;r<n;r++) if(a[p]+a[q]+a[r]==0) return 1;\n    return 0;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int n;\n    scanf(\"%d\",&n);\n    int a[n];\n    for(int i=0;i<n;i++) scanf(\"%d\",&a[i]);\n    printf(\"%s\\n\",any_triple_zero(a,n)?\"True\":\"False\");\n    return 0;\n}"}],
        # prog5
        [{"clause_id": "check_triple_sum",
          "code": "int check_triple_sum(int *nums, int cnt) {\n    for(int x=0;x<cnt-2;x++) for(int y=x+1;y<cnt-1;y++) for(int z=y+1;z<cnt;z++) if(nums[x]+nums[y]+nums[z]==0) return 1;\n    return 0;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int cnt;\n    scanf(\"%d\",&cnt);\n    int nums[cnt];\n    for(int i=0;i<cnt;i++) scanf(\"%d\",&nums[i]);\n    printf(\"%s\\n\",check_triple_sum(nums,cnt)?\"True\":\"False\");\n    return 0;\n}"}],
    ]
}

# 041_car_race_collision (2 clauses)
FORMAT_B_PROGRAMS["041"] = {
    "includes": ["#include <stdio.h>"],
    "programs": [
        None,
        [{"clause_id": "collision_count",
          "code": "int collision_count(int n) {\n    return n * n;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int n;\n    scanf(\"%d\",&n);\n    printf(\"%d\\n\",collision_count(n));\n    return 0;\n}"}],
        [{"clause_id": "total_collisions",
          "code": "int total_collisions(int cars) {\n    return cars * cars;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int cars;\n    scanf(\"%d\",&cars);\n    printf(\"%d\\n\",total_collisions(cars));\n    return 0;\n}"}],
        [{"clause_id": "race_result",
          "code": "int race_result(int num) {\n    int res = num;\n    res *= num;\n    return res;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int num;\n    scanf(\"%d\",&num);\n    printf(\"%d\\n\",race_result(num));\n    return 0;\n}"}],
        [{"clause_id": "compute_collisions",
          "code": "int compute_collisions(int k) {\n    return k * k;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int k;\n    scanf(\"%d\",&k);\n    printf(\"%d\\n\",compute_collisions(k));\n    return 0;\n}"}],
    ]
}

# 042_incr_list (2 clauses)
FORMAT_B_PROGRAMS["042"] = {
    "includes": ["#include <stdio.h>"],
    "programs": [
        None,
        [{"clause_id": "add_one",
          "code": "void add_one(int *arr, int n) {\n    for(int i=0;i<n;i++){if(i)printf(\" \");printf(\"%d\",arr[i]+1);}\n    printf(\"\\n\");\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int n;\n    scanf(\"%d\",&n);\n    int arr[n];\n    for(int i=0;i<n;i++) scanf(\"%d\",&arr[i]);\n    add_one(arr,n);\n    return 0;\n}"}],
        [{"clause_id": "increment_vals",
          "code": "void increment_vals(int *v, int sz) {\n    int i=0;\n    while(i<sz){if(i)printf(\" \");printf(\"%d\",v[i]+1);i++;}\n    printf(\"\\n\");\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int sz;\n    scanf(\"%d\",&sz);\n    int v[sz];\n    for(int i=0;i<sz;i++) scanf(\"%d\",&v[i]);\n    increment_vals(v,sz);\n    return 0;\n}"}],
        [{"clause_id": "bump_up",
          "code": "void bump_up(int *nums, int cnt) {\n    for(int k=0;k<cnt;k++){printf(\"%d\",nums[k]+1);if(k<cnt-1)printf(\" \");}\n    printf(\"\\n\");\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int cnt;\n    scanf(\"%d\",&cnt);\n    int nums[cnt];\n    for(int i=0;i<cnt;i++) scanf(\"%d\",&nums[i]);\n    bump_up(nums,cnt);\n    return 0;\n}"}],
        [{"clause_id": "plus_one",
          "code": "void plus_one(int *data, int len) {\n    for(int i=0;i<len;i++){if(i)printf(\" \");printf(\"%d\",data[i]+1);}\n    printf(\"\\n\");\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int len;\n    scanf(\"%d\",&len);\n    int data[len];\n    for(int i=0;i<len;i++) scanf(\"%d\",&data[i]);\n    plus_one(data,len);\n    return 0;\n}"}],
    ]
}

# 043_pairs_sum_to_zero (2 clauses)
FORMAT_B_PROGRAMS["043"] = {
    "includes": ["#include <stdio.h>"],
    "programs": [
        None,
        [{"clause_id": "pair_zero_sum",
          "code": "int pair_zero_sum(int *arr, int n) {\n    for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) if(arr[i]+arr[j]==0) return 1;\n    return 0;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int n;\n    scanf(\"%d\",&n);\n    int arr[n];\n    for(int i=0;i<n;i++) scanf(\"%d\",&arr[i]);\n    printf(\"%s\\n\",pair_zero_sum(arr,n)?\"True\":\"False\");\n    return 0;\n}"}],
        [{"clause_id": "two_sum_zero",
          "code": "int two_sum_zero(int *v, int sz) {\n    int i=0;\n    while(i<sz){int j=i+1;while(j<sz){if(v[i]+v[j]==0)return 1;j++;}i++;}\n    return 0;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int sz;\n    scanf(\"%d\",&sz);\n    int v[sz];\n    for(int i=0;i<sz;i++) scanf(\"%d\",&v[i]);\n    printf(\"%s\\n\",two_sum_zero(v,sz)?\"True\":\"False\");\n    return 0;\n}"}],
        [{"clause_id": "any_pair_zero",
          "code": "int any_pair_zero(int *nums, int cnt) {\n    for(int a=0;a<cnt;a++) for(int b=a+1;b<cnt;b++) if(nums[a]+nums[b]==0) return 1;\n    return 0;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int cnt;\n    scanf(\"%d\",&cnt);\n    int nums[cnt];\n    for(int i=0;i<cnt;i++) scanf(\"%d\",&nums[i]);\n    printf(\"%s\\n\",any_pair_zero(nums,cnt)?\"True\":\"False\");\n    return 0;\n}"}],
        [{"clause_id": "opposite_exists",
          "code": "int opposite_exists(int *data, int n) {\n    for(int p=0;p<n-1;p++) for(int q=p+1;q<n;q++) if(data[p]+data[q]==0) return 1;\n    return 0;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int n;\n    scanf(\"%d\",&n);\n    int data[n];\n    for(int i=0;i<n;i++) scanf(\"%d\",&data[i]);\n    printf(\"%s\\n\",opposite_exists(data,n)?\"True\":\"False\");\n    return 0;\n}"}],
    ]
}

# 044_change_base (2 clauses)
FORMAT_B_PROGRAMS["044"] = {
    "includes": ["#include <stdio.h>", "#include <stdlib.h>"],
    "programs": [
        None,
        [{"clause_id": "to_base",
          "code": "void to_base(int num, int base, char *out) {\n    if(num==0){strcpy(out,\"0\");return;}\n    char tmp[100];int idx=0;\n    while(num>0){tmp[idx++]='0'+(num%base);num/=base;}\n    for(int i=0;i<idx;i++) out[i]=tmp[idx-1-i];\n    out[idx]='\\0';\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int num,base;\n    scanf(\"%d %d\",&num,&base);\n    char out[100];\n    to_base(num,base,out);\n    printf(\"%s\\n\",out);\n    return 0;\n}"}],
        [{"clause_id": "convert_base",
          "code": "void convert_base(int n, int b, char *res) {\n    if(n==0){res[0]='0';res[1]='\\0';return;}\n    char rev[100];int len=0;\n    while(n>0){rev[len++]='0'+(n%b);n/=b;}\n    for(int i=0;i<len;i++) res[i]=rev[len-1-i];\n    res[len]='\\0';\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int n,b;\n    scanf(\"%d %d\",&n,&b);\n    char res[100];\n    convert_base(n,b,res);\n    printf(\"%s\\n\",res);\n    return 0;\n}"}],
        [{"clause_id": "int_to_base",
          "code": "void int_to_base(int val, int radix, char *buf) {\n    if(val==0){buf[0]='0';buf[1]='\\0';return;}\n    char tmp[100];int sz=0;\n    while(val>0){tmp[sz++]='0'+(val%radix);val/=radix;}\n    for(int i=0;i<sz;i++) buf[i]=tmp[sz-1-i];\n    buf[sz]='\\0';\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int val,radix;\n    scanf(\"%d %d\",&val,&radix);\n    char buf[100];\n    int_to_base(val,radix,buf);\n    printf(\"%s\\n\",buf);\n    return 0;\n}"}],
        [{"clause_id": "num_in_base",
          "code": "void num_in_base(int x, int r, char *s) {\n    if(x==0){s[0]='0';s[1]='\\0';return;}\n    char t[100];int k=0;\n    while(x>0){t[k++]='0'+(x%r);x/=r;}\n    for(int i=0;i<k;i++) s[i]=t[k-1-i];\n    s[k]='\\0';\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int x,r;\n    scanf(\"%d %d\",&x,&r);\n    char s[100];\n    num_in_base(x,r,s);\n    printf(\"%s\\n\",s);\n    return 0;\n}"}],
    ]
}

# 045_triangle_area (2 clauses)
FORMAT_B_PROGRAMS["045"] = {
    "includes": ["#include <stdio.h>"],
    "programs": [
        None,
        [{"clause_id": "tri_area",
          "code": "double tri_area(double a, double h) {\n    return a * h / 2.0;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    double a,h;\n    scanf(\"%lf %lf\",&a,&h);\n    printf(\"%f\\n\",tri_area(a,h));\n    return 0;\n}"}],
        [{"clause_id": "area_of_triangle",
          "code": "double area_of_triangle(double base, double height) {\n    return 0.5 * base * height;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    double base,height;\n    scanf(\"%lf %lf\",&base,&height);\n    printf(\"%f\\n\",area_of_triangle(base,height));\n    return 0;\n}"}],
        [{"clause_id": "compute_area",
          "code": "double compute_area(double b, double ht) {\n    double area = b * ht;\n    return area / 2.0;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    double b,ht;\n    scanf(\"%lf %lf\",&b,&ht);\n    printf(\"%f\\n\",compute_area(b,ht));\n    return 0;\n}"}],
        [{"clause_id": "triangle_surface",
          "code": "double triangle_surface(double w, double h) {\n    return w * h * 0.5;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    double w,h;\n    scanf(\"%lf %lf\",&w,&h);\n    printf(\"%f\\n\",triangle_surface(w,h));\n    return 0;\n}"}],
    ]
}

# 046_fib4 (2 clauses)
FORMAT_B_PROGRAMS["046"] = {
    "includes": ["#include <stdio.h>"],
    "programs": [
        None,
        [{"clause_id": "fib4_seq",
          "code": "int fib4_seq(int n) {\n    if(n<2) return 0;\n    if(n==2) return 2;\n    if(n==3) return 0;\n    int w=0,x=0,y=2,z=0;\n    for(int i=4;i<=n;i++){int nxt=w+x+y+z;w=x;x=y;y=z;z=nxt;}\n    return z;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int n;\n    scanf(\"%d\",&n);\n    printf(\"%d\\n\",fib4_seq(n));\n    return 0;\n}"}],
        [{"clause_id": "compute_fib4",
          "code": "int compute_fib4(int idx) {\n    if(idx==0||idx==1||idx==3) return 0;\n    if(idx==2) return 2;\n    int a=0,b=0,c=2,d=0;\n    int i=4;\n    while(i<=idx){int nxt=a+b+c+d;a=b;b=c;c=d;d=nxt;i++;}\n    return d;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int idx;\n    scanf(\"%d\",&idx);\n    printf(\"%d\\n\",compute_fib4(idx));\n    return 0;\n}"}],
        [{"clause_id": "fib4_value",
          "code": "int fib4_value(int n) {\n    int f[1001];\n    f[0]=0;f[1]=0;f[2]=2;f[3]=0;\n    for(int i=4;i<=n;i++) f[i]=f[i-1]+f[i-2]+f[i-3]+f[i-4];\n    return f[n];\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int n;\n    scanf(\"%d\",&n);\n    printf(\"%d\\n\",fib4_value(n));\n    return 0;\n}"}],
        [{"clause_id": "four_fib",
          "code": "int four_fib(int n) {\n    if(n<2) return 0;\n    if(n==2) return 2;\n    if(n==3) return 0;\n    int p=0,q=0,r=2,s=0;\n    for(int k=4;k<=n;k++){int t=p+q+r+s;p=q;q=r;r=s;s=t;}\n    return s;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int n;\n    scanf(\"%d\",&n);\n    printf(\"%d\\n\",four_fib(n));\n    return 0;\n}"}],
    ]
}

# 047_median (2 clauses)
FORMAT_B_PROGRAMS["047"] = {
    "includes": ["#include <stdio.h>"],
    "programs": [
        None,
        [{"clause_id": "find_median",
          "code": "double find_median(int *arr, int n) {\n    int s[n];\n    for(int i=0;i<n;i++) s[i]=arr[i];\n    for(int i=0;i<n-1;i++) for(int j=0;j<n-i-1;j++) if(s[j]>s[j+1]){int t=s[j];s[j]=s[j+1];s[j+1]=t;}\n    if(n%2==0) return (s[n/2-1]+s[n/2])/2.0;\n    return s[n/2];\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int n;\n    scanf(\"%d\",&n);\n    int arr[n];\n    for(int i=0;i<n;i++) scanf(\"%d\",&arr[i]);\n    double r=find_median(arr,n);\n    if(r==(int)r) printf(\"%d\\n\",(int)r);\n    else printf(\"%.1f\\n\",r);\n    return 0;\n}"}],
        [{"clause_id": "calc_median",
          "code": "double calc_median(int *v, int sz) {\n    int tmp[sz];\n    for(int i=0;i<sz;i++) tmp[i]=v[i];\n    for(int i=0;i<sz-1;i++) for(int j=i+1;j<sz;j++) if(tmp[i]>tmp[j]){int t=tmp[i];tmp[i]=tmp[j];tmp[j]=t;}\n    if(sz%2==0) return (tmp[sz/2-1]+tmp[sz/2])/2.0;\n    return tmp[sz/2];\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int sz;\n    scanf(\"%d\",&sz);\n    int v[sz];\n    for(int i=0;i<sz;i++) scanf(\"%d\",&v[i]);\n    double m=calc_median(v,sz);\n    if(m==(int)m) printf(\"%d\\n\",(int)m);\n    else printf(\"%.1f\\n\",m);\n    return 0;\n}"}],
        [{"clause_id": "middle_value",
          "code": "double middle_value(int *a, int n) {\n    int b[n];\n    for(int i=0;i<n;i++) b[i]=a[i];\n    int i=0;\n    while(i<n-1){int j=0;while(j<n-i-1){if(b[j]>b[j+1]){int t=b[j];b[j]=b[j+1];b[j+1]=t;}j++;}i++;}\n    if(n%2==0) return (b[n/2-1]+b[n/2])/2.0;\n    return b[n/2];\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int n;\n    scanf(\"%d\",&n);\n    int a[n];\n    for(int i=0;i<n;i++) scanf(\"%d\",&a[i]);\n    double m=middle_value(a,n);\n    if(m==(int)m) printf(\"%d\\n\",(int)m);\n    else printf(\"%.1f\\n\",m);\n    return 0;\n}"}],
        [{"clause_id": "get_median",
          "code": "double get_median(int *nums, int cnt) {\n    int cpy[cnt];\n    for(int i=0;i<cnt;i++) cpy[i]=nums[i];\n    for(int i=0;i<cnt-1;i++) for(int j=0;j<cnt-i-1;j++) if(cpy[j]>cpy[j+1]){int tmp=cpy[j];cpy[j]=cpy[j+1];cpy[j+1]=tmp;}\n    if(cnt%2==0) return (cpy[cnt/2-1]+cpy[cnt/2])/2.0;\n    return cpy[cnt/2];\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int cnt;\n    scanf(\"%d\",&cnt);\n    int nums[cnt];\n    for(int i=0;i<cnt;i++) scanf(\"%d\",&nums[i]);\n    double m=get_median(nums,cnt);\n    if(m==(int)m) printf(\"%d\\n\",(int)m);\n    else printf(\"%.1f\\n\",m);\n    return 0;\n}"}],
    ]
}

# 048_is_palindrome (2 clauses)
FORMAT_B_PROGRAMS["048"] = {
    "includes": ["#include <stdio.h>", "#include <string.h>"],
    "programs": [
        None,
        [{"clause_id": "check_palindrome",
          "code": "int check_palindrome(char *s) {\n    int n=strlen(s);\n    for(int i=0;i<n/2;i++) if(s[i]!=s[n-1-i]) return 0;\n    return 1;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    char s[1000];\n    scanf(\"%s\",s);\n    printf(\"%s\\n\",check_palindrome(s)?\"True\":\"False\");\n    return 0;\n}"}],
        [{"clause_id": "pal_test",
          "code": "int pal_test(char *str) {\n    int len=strlen(str),lo=0,hi=len-1;\n    while(lo<hi){if(str[lo]!=str[hi])return 0;lo++;hi--;}\n    return 1;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    char str[1000];\n    scanf(\"%s\",str);\n    printf(\"%s\\n\",pal_test(str)?\"True\":\"False\");\n    return 0;\n}"}],
        [{"clause_id": "palindrome_check",
          "code": "int palindrome_check(char *w) {\n    int n=strlen(w);\n    int i=0;\n    while(i<n/2){if(w[i]!=w[n-1-i])return 0;i++;}\n    return 1;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    char w[1000];\n    scanf(\"%s\",w);\n    printf(\"%s\\n\",palindrome_check(w)?\"True\":\"False\");\n    return 0;\n}"}],
        [{"clause_id": "is_mirror",
          "code": "int is_mirror(char *buf) {\n    int n=strlen(buf);\n    for(int k=0;k<n/2;k++) if(buf[k]!=buf[n-1-k]) return 0;\n    return 1;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    char buf[1000];\n    scanf(\"%s\",buf);\n    printf(\"%s\\n\",is_mirror(buf)?\"True\":\"False\");\n    return 0;\n}"}],
    ]
}

# 049_modp (2 clauses)
FORMAT_B_PROGRAMS["049"] = {
    "includes": ["#include <stdio.h>"],
    "programs": [
        None,
        [{"clause_id": "mod_power2",
          "code": "int mod_power2(int n, int p) {\n    int res=1;\n    for(int i=0;i<n;i++) res=(res*2)%p;\n    return res;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int n,p;\n    scanf(\"%d %d\",&n,&p);\n    printf(\"%d\\n\",mod_power2(n,p));\n    return 0;\n}"}],
        [{"clause_id": "two_pow_mod",
          "code": "int two_pow_mod(int exp, int mod) {\n    int val=1;\n    int i=0;\n    while(i<exp){val=(val*2)%mod;i++;}\n    return val;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int exp,mod;\n    scanf(\"%d %d\",&exp,&mod);\n    printf(\"%d\\n\",two_pow_mod(exp,mod));\n    return 0;\n}"}],
        [{"clause_id": "power_mod",
          "code": "int power_mod(int n, int m) {\n    int r=1;\n    for(int k=0;k<n;k++) r=(r*2)%m;\n    return r;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int n,m;\n    scanf(\"%d %d\",&n,&m);\n    printf(\"%d\\n\",power_mod(n,m));\n    return 0;\n}"}],
        [{"clause_id": "modular_exp",
          "code": "int modular_exp(int n, int p) {\n    int x=1;\n    for(int i=n;i>0;i--) x=(x*2)%p;\n    return x;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int n,p;\n    scanf(\"%d %d\",&n,&p);\n    printf(\"%d\\n\",modular_exp(n,p));\n    return 0;\n}"}],
    ]
}

# 051_remove_vowels (2 clauses)
FORMAT_B_PROGRAMS["051"] = {
    "includes": ["#include <stdio.h>", "#include <string.h>"],
    "programs": [
        None,
        [{"clause_id": "strip_vowels",
          "code": "void strip_vowels(char *s) {\n    for(int i=0;s[i];i++){\n        char c=s[i];\n        if(c!='a'&&c!='e'&&c!='i'&&c!='o'&&c!='u'&&c!='A'&&c!='E'&&c!='I'&&c!='O'&&c!='U')\n            printf(\"%c\",c);\n    }\n    printf(\"\\n\");\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    char s[1000];\n    scanf(\"%s\",s);\n    strip_vowels(s);\n    return 0;\n}"}],
        [{"clause_id": "drop_vowels",
          "code": "void drop_vowels(char *str) {\n    char vowels[]=\"aeiouAEIOU\";\n    int i=0;\n    while(str[i]){\n        int is_v=0;\n        for(int k=0;vowels[k];k++) if(str[i]==vowels[k]){is_v=1;break;}\n        if(!is_v) printf(\"%c\",str[i]);\n        i++;\n    }\n    printf(\"\\n\");\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    char str[1000];\n    scanf(\"%s\",str);\n    drop_vowels(str);\n    return 0;\n}"}],
        [{"clause_id": "consonants_only",
          "code": "void consonants_only(char *w) {\n    for(int k=0;w[k];k++){\n        char c=w[k];\n        if(c!='a'&&c!='e'&&c!='i'&&c!='o'&&c!='u'&&\n           c!='A'&&c!='E'&&c!='I'&&c!='O'&&c!='U')\n            putchar(c);\n    }\n    putchar('\\n');\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    char w[1000];\n    scanf(\"%s\",w);\n    consonants_only(w);\n    return 0;\n}"}],
        [{"clause_id": "filter_vowels",
          "code": "void filter_vowels(char *buf) {\n    for(int i=0;buf[i];i++){\n        char c=buf[i];\n        if(strchr(\"aeiouAEIOU\",c)==NULL) printf(\"%c\",c);\n    }\n    printf(\"\\n\");\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    char buf[1000];\n    scanf(\"%s\",buf);\n    filter_vowels(buf);\n    return 0;\n}"}],
    ]
}

# 052_below_threshold (2 clauses)
FORMAT_B_PROGRAMS["052"] = {
    "includes": ["#include <stdio.h>"],
    "programs": [
        None,
        [{"clause_id": "all_below",
          "code": "int all_below(int *arr, int n, int t) {\n    for(int i=0;i<n;i++) if(arr[i]>=t) return 0;\n    return 1;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int n,t;\n    scanf(\"%d %d\",&n,&t);\n    int arr[n];\n    for(int i=0;i<n;i++) scanf(\"%d\",&arr[i]);\n    printf(\"%s\\n\",all_below(arr,n,t)?\"True\":\"False\");\n    return 0;\n}"}],
        [{"clause_id": "under_limit",
          "code": "int under_limit(int *v, int sz, int limit) {\n    int i=0;\n    while(i<sz){if(v[i]>=limit)return 0;i++;}\n    return 1;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int sz,limit;\n    scanf(\"%d %d\",&sz,&limit);\n    int v[sz];\n    for(int i=0;i<sz;i++) scanf(\"%d\",&v[i]);\n    printf(\"%s\\n\",under_limit(v,sz,limit)?\"True\":\"False\");\n    return 0;\n}"}],
        [{"clause_id": "check_threshold",
          "code": "int check_threshold(int *nums, int cnt, int thr) {\n    for(int k=0;k<cnt;k++) if(nums[k]>=thr) return 0;\n    return 1;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int cnt,thr;\n    scanf(\"%d %d\",&cnt,&thr);\n    int nums[cnt];\n    for(int i=0;i<cnt;i++) scanf(\"%d\",&nums[i]);\n    printf(\"%s\\n\",check_threshold(nums,cnt,thr)?\"True\":\"False\");\n    return 0;\n}"}],
        [{"clause_id": "less_than_max",
          "code": "int less_than_max(int *data, int len, int max) {\n    for(int i=0;i<len;i++) if(data[i]>=max) return 0;\n    return 1;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int len,max;\n    scanf(\"%d %d\",&len,&max);\n    int data[len];\n    for(int i=0;i<len;i++) scanf(\"%d\",&data[i]);\n    printf(\"%s\\n\",less_than_max(data,len,max)?\"True\":\"False\");\n    return 0;\n}"}],
    ]
}

# 053_add (2 clauses)
FORMAT_B_PROGRAMS["053"] = {
    "includes": ["#include <stdio.h>"],
    "programs": [
        None,
        [{"clause_id": "sum_two",
          "code": "int sum_two(int x, int y) {\n    return x + y;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int x,y;\n    scanf(\"%d %d\",&x,&y);\n    printf(\"%d\\n\",sum_two(x,y));\n    return 0;\n}"}],
        [{"clause_id": "add_vals",
          "code": "int add_vals(int a, int b) {\n    int res=a;\n    res+=b;\n    return res;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int a,b;\n    scanf(\"%d %d\",&a,&b);\n    printf(\"%d\\n\",add_vals(a,b));\n    return 0;\n}"}],
        [{"clause_id": "plus",
          "code": "int plus(int m, int n) {\n    return m + n;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int m,n;\n    scanf(\"%d %d\",&m,&n);\n    printf(\"%d\\n\",plus(m,n));\n    return 0;\n}"}],
        [{"clause_id": "integer_add",
          "code": "int integer_add(int p, int q) {\n    return p + q;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int p,q;\n    scanf(\"%d %d\",&p,&q);\n    printf(\"%d\\n\",integer_add(p,q));\n    return 0;\n}"}],
    ]
}

# 054_same_chars (2 clauses)
FORMAT_B_PROGRAMS["054"] = {
    "includes": ["#include <stdio.h>", "#include <string.h>"],
    "programs": [
        None,
        [{"clause_id": "equal_char_freq",
          "code": "int equal_char_freq(char *a, char *b) {\n    int f1[256]={0},f2[256]={0};\n    for(int i=0;a[i];i++) f1[(int)a[i]]++;\n    for(int i=0;b[i];i++) f2[(int)b[i]]++;\n    for(int i=0;i<256;i++) if(f1[i]!=f2[i]) return 0;\n    return 1;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    char a[1000],b[1000];\n    if(fgets(a,sizeof(a),stdin)) a[strcspn(a,\"\\n\")]=0;\n    if(fgets(b,sizeof(b),stdin)) b[strcspn(b,\"\\n\")]=0;\n    printf(\"%s\\n\",equal_char_freq(a,b)?\"True\":\"False\");\n    return 0;\n}"}],
        [{"clause_id": "anagram_check",
          "code": "int anagram_check(char *p, char *q) {\n    int c1[256]={0},c2[256]={0};\n    for(int i=0;p[i];i++) c1[(unsigned char)p[i]]++;\n    for(int i=0;q[i];i++) c2[(unsigned char)q[i]]++;\n    for(int i=0;i<256;i++) if(c1[i]!=c2[i]) return 0;\n    return 1;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    char p[1000],q[1000];\n    if(fgets(p,sizeof(p),stdin)) p[strcspn(p,\"\\n\")]=0;\n    if(fgets(q,sizeof(q),stdin)) q[strcspn(q,\"\\n\")]=0;\n    printf(\"%s\\n\",anagram_check(p,q)?\"True\":\"False\");\n    return 0;\n}"}],
        [{"clause_id": "chars_match",
          "code": "int chars_match(char *s1, char *s2) {\n    int t1[256]={0},t2[256]={0};\n    int i=0;\n    while(s1[i]) t1[(unsigned char)s1[i++]]++;\n    i=0;\n    while(s2[i]) t2[(unsigned char)s2[i++]]++;\n    for(int k=0;k<256;k++) if(t1[k]!=t2[k]) return 0;\n    return 1;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    char s1[1000],s2[1000];\n    if(fgets(s1,sizeof(s1),stdin)) s1[strcspn(s1,\"\\n\")]=0;\n    if(fgets(s2,sizeof(s2),stdin)) s2[strcspn(s2,\"\\n\")]=0;\n    printf(\"%s\\n\",chars_match(s1,s2)?\"True\":\"False\");\n    return 0;\n}"}],
        [{"clause_id": "same_frequencies",
          "code": "int same_frequencies(char *x, char *y) {\n    int a[256]={0},b[256]={0};\n    for(int i=0;x[i];i++) a[(unsigned char)x[i]]++;\n    for(int i=0;y[i];i++) b[(unsigned char)y[i]]++;\n    for(int i=0;i<256;i++) if(a[i]!=b[i]) return 0;\n    return 1;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    char x[1000],y[1000];\n    if(fgets(x,sizeof(x),stdin)) x[strcspn(x,\"\\n\")]=0;\n    if(fgets(y,sizeof(y),stdin)) y[strcspn(y,\"\\n\")]=0;\n    printf(\"%s\\n\",same_frequencies(x,y)?\"True\":\"False\");\n    return 0;\n}"}],
    ]
}

# 055_fib (2 clauses)
FORMAT_B_PROGRAMS["055"] = {
    "includes": ["#include <stdio.h>"],
    "programs": [
        None,
        [{"clause_id": "fibonacci",
          "code": "int fibonacci(int n) {\n    if(n<=0) return 0;\n    if(n==1) return 1;\n    int a=0,b=1;\n    for(int i=2;i<=n;i++){int t=a+b;a=b;b=t;}\n    return b;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int n;\n    scanf(\"%d\",&n);\n    printf(\"%d\\n\",fibonacci(n));\n    return 0;\n}"}],
        [{"clause_id": "fib_iter",
          "code": "int fib_iter(int n) {\n    if(n==0) return 0;\n    if(n==1) return 1;\n    int p=0,q=1,k=2;\n    while(k<=n){int r=p+q;p=q;q=r;k++;}\n    return q;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int n;\n    scanf(\"%d\",&n);\n    printf(\"%d\\n\",fib_iter(n));\n    return 0;\n}"}],
        [{"clause_id": "nth_fib",
          "code": "int nth_fib(int idx) {\n    if(idx==0) return 0;\n    int x=0,y=1;\n    for(int i=1;i<idx;i++){int t=x+y;x=y;y=t;}\n    return y;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int idx;\n    scanf(\"%d\",&idx);\n    printf(\"%d\\n\",nth_fib(idx));\n    return 0;\n}"}],
        [{"clause_id": "fib_number",
          "code": "int fib_number(int n) {\n    if(n<2) return n;\n    int prev=0,curr=1;\n    for(int k=2;k<=n;k++){int nxt=prev+curr;prev=curr;curr=nxt;}\n    return curr;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int n;\n    scanf(\"%d\",&n);\n    printf(\"%d\\n\",fib_number(n));\n    return 0;\n}"}],
    ]
}

# 056_correct_bracketing (2 clauses)
FORMAT_B_PROGRAMS["056"] = {
    "includes": ["#include <stdio.h>"],
    "programs": [
        None,
        [{"clause_id": "balanced_brackets",
          "code": "int balanced_brackets(char *s) {\n    int cnt=0;\n    for(int i=0;s[i];i++){if(s[i]=='<')cnt++;else if(s[i]=='>')cnt--;if(cnt<0)return 0;}\n    return cnt==0;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    char s[1000];\n    scanf(\"%s\",s);\n    printf(\"%s\\n\",balanced_brackets(s)?\"True\":\"False\");\n    return 0;\n}"}],
        [{"clause_id": "angle_balance",
          "code": "int angle_balance(char *str) {\n    int d=0;\n    int i=0;\n    while(str[i]){if(str[i]=='<')d++;else if(str[i]=='>')d--;if(d<0)return 0;i++;}\n    return d==0;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    char str[1000];\n    scanf(\"%s\",str);\n    printf(\"%s\\n\",angle_balance(str)?\"True\":\"False\");\n    return 0;\n}"}],
        [{"clause_id": "check_angles",
          "code": "int check_angles(char *w) {\n    int open=0;\n    for(int k=0;w[k];k++){if(w[k]=='<')open++;else if(w[k]=='>')open--;if(open<0)return 0;}\n    return open==0;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    char w[1000];\n    scanf(\"%s\",w);\n    printf(\"%s\\n\",check_angles(w)?\"True\":\"False\");\n    return 0;\n}"}],
        [{"clause_id": "valid_angle_brackets",
          "code": "int valid_angle_brackets(char *buf) {\n    int level=0;\n    for(int i=0;buf[i];i++){if(buf[i]=='<')level++;else if(buf[i]=='>')level--;if(level<0)return 0;}\n    return level==0;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    char buf[1000];\n    scanf(\"%s\",buf);\n    printf(\"%s\\n\",valid_angle_brackets(buf)?\"True\":\"False\");\n    return 0;\n}"}],
    ]
}

# 057_monotonic (2 clauses)
FORMAT_B_PROGRAMS["057"] = {
    "includes": ["#include <stdio.h>"],
    "programs": [
        None,
        [{"clause_id": "is_monotone",
          "code": "int is_monotone(int *arr, int n) {\n    if(n<=1) return 1;\n    int inc=1,dec=1;\n    for(int i=1;i<n;i++){if(arr[i]>arr[i-1])dec=0;if(arr[i]<arr[i-1])inc=0;}\n    return inc||dec;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int n;\n    scanf(\"%d\",&n);\n    int arr[n];\n    for(int i=0;i<n;i++) scanf(\"%d\",&arr[i]);\n    printf(\"%s\\n\",is_monotone(arr,n)?\"True\":\"False\");\n    return 0;\n}"}],
        [{"clause_id": "monotone_check",
          "code": "int monotone_check(int *v, int sz) {\n    int up=1,dn=1;\n    int i=1;\n    while(i<sz){if(v[i]<v[i-1])up=0;if(v[i]>v[i-1])dn=0;i++;}\n    return up||dn;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int sz;\n    scanf(\"%d\",&sz);\n    int v[sz];\n    for(int i=0;i<sz;i++) scanf(\"%d\",&v[i]);\n    printf(\"%s\\n\",monotone_check(v,sz)?\"True\":\"False\");\n    return 0;\n}"}],
        [{"clause_id": "non_decreasing_or_increasing",
          "code": "int non_decreasing_or_increasing(int *a, int n) {\n    int asc=1,desc=1;\n    for(int k=1;k<n;k++){if(a[k]<a[k-1])asc=0;if(a[k]>a[k-1])desc=0;}\n    return asc||desc;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int n;\n    scanf(\"%d\",&n);\n    int a[n];\n    for(int i=0;i<n;i++) scanf(\"%d\",&a[i]);\n    printf(\"%s\\n\",non_decreasing_or_increasing(a,n)?\"True\":\"False\");\n    return 0;\n}"}],
        [{"clause_id": "sorted_order",
          "code": "int sorted_order(int *nums, int cnt) {\n    if(cnt<=1) return 1;\n    int gt=1,lt=1;\n    for(int i=1;i<cnt;i++){if(nums[i]>nums[i-1])lt=0;if(nums[i]<nums[i-1])gt=0;}\n    return gt||lt;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int cnt;\n    scanf(\"%d\",&cnt);\n    int nums[cnt];\n    for(int i=0;i<cnt;i++) scanf(\"%d\",&nums[i]);\n    printf(\"%s\\n\",sorted_order(nums,cnt)?\"True\":\"False\");\n    return 0;\n}"}],
    ]
}

# 058_common (2 clauses)
FORMAT_B_PROGRAMS["058"] = {
    "includes": ["#include <stdio.h>"],
    "programs": [
        None,
        [{"clause_id": "find_common",
          "code": "void find_common(int *a, int na, int *b, int nb, int *res, int *cnt) {\n    *cnt=0;\n    for(int i=0;i<na;i++) for(int j=0;j<nb;j++) if(a[i]==b[j]){\n        int dup=0;for(int k=0;k<*cnt;k++) if(res[k]==a[i]){dup=1;break;}\n        if(!dup) res[(*cnt)++]=a[i];break;\n    }\n    for(int i=0;i<*cnt-1;i++) for(int j=0;j<*cnt-i-1;j++) if(res[j]>res[j+1]){int t=res[j];res[j]=res[j+1];res[j+1]=t;}\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int n1,n2;\n    scanf(\"%d\",&n1);int a[n1];for(int i=0;i<n1;i++) scanf(\"%d\",&a[i]);\n    scanf(\"%d\",&n2);int b[n2];for(int i=0;i<n2;i++) scanf(\"%d\",&b[i]);\n    int res[100],cnt;\n    find_common(a,n1,b,n2,res,&cnt);\n    for(int i=0;i<cnt;i++){if(i)printf(\" \");printf(\"%d\",res[i]);}printf(\"\\n\");\n    return 0;\n}"}],
        [{"clause_id": "intersect_sorted",
          "code": "void intersect_sorted(int *x, int nx, int *y, int ny, int *out, int *sz) {\n    *sz=0;\n    for(int i=0;i<nx;i++) for(int j=0;j<ny;j++) if(x[i]==y[j]){\n        int found=0;for(int k=0;k<*sz;k++) if(out[k]==x[i]){found=1;break;}\n        if(!found) out[(*sz)++]=x[i];break;\n    }\n    for(int i=0;i<*sz-1;i++) for(int j=i+1;j<*sz;j++) if(out[i]>out[j]){int t=out[i];out[i]=out[j];out[j]=t;}\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int n1,n2;\n    scanf(\"%d\",&n1);int x[n1];for(int i=0;i<n1;i++) scanf(\"%d\",&x[i]);\n    scanf(\"%d\",&n2);int y[n2];for(int i=0;i<n2;i++) scanf(\"%d\",&y[i]);\n    int out[100],sz;\n    intersect_sorted(x,n1,y,n2,out,&sz);\n    for(int i=0;i<sz;i++){if(i)printf(\" \");printf(\"%d\",out[i]);}printf(\"\\n\");\n    return 0;\n}"}],
        [{"clause_id": "shared_elements",
          "code": "void shared_elements(int *p, int np, int *q, int nq, int *r, int *nr) {\n    *nr=0;\n    for(int i=0;i<np;i++) for(int j=0;j<nq;j++) if(p[i]==q[j]){\n        int dup=0;for(int k=0;k<*nr;k++) if(r[k]==p[i]){dup=1;break;}\n        if(!dup) r[(*nr)++]=p[i];break;\n    }\n    for(int i=0;i<*nr-1;i++) for(int j=i+1;j<*nr;j++) if(r[i]>r[j]){int t=r[i];r[i]=r[j];r[j]=t;}\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int np,nq;\n    scanf(\"%d\",&np);int p[np];for(int i=0;i<np;i++) scanf(\"%d\",&p[i]);\n    scanf(\"%d\",&nq);int q[nq];for(int i=0;i<nq;i++) scanf(\"%d\",&q[i]);\n    int r[100],nr;\n    shared_elements(p,np,q,nq,r,&nr);\n    for(int i=0;i<nr;i++){if(i)printf(\" \");printf(\"%d\",r[i]);}printf(\"\\n\");\n    return 0;\n}"}],
        [{"clause_id": "common_vals",
          "code": "void common_vals(int *a, int na, int *b, int nb, int *res, int *cnt) {\n    *cnt=0;\n    for(int i=0;i<na;i++) for(int j=0;j<nb;j++) if(a[i]==b[j]){\n        int in=0;for(int k=0;k<*cnt;k++) if(res[k]==a[i]){in=1;break;}\n        if(!in) res[(*cnt)++]=a[i];break;\n    }\n    int i=0;\n    while(i<*cnt-1){int j=0;while(j<*cnt-i-1){if(res[j]>res[j+1]){int t=res[j];res[j]=res[j+1];res[j+1]=t;}j++;}i++;}\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int na,nb;\n    scanf(\"%d\",&na);int a[na];for(int i=0;i<na;i++) scanf(\"%d\",&a[i]);\n    scanf(\"%d\",&nb);int b[nb];for(int i=0;i<nb;i++) scanf(\"%d\",&b[i]);\n    int res[100],cnt;\n    common_vals(a,na,b,nb,res,&cnt);\n    for(int i=0;i<cnt;i++){if(i)printf(\" \");printf(\"%d\",res[i]);}printf(\"\\n\");\n    return 0;\n}"}],
    ]
}

# 059_largest_prime_factor (3 clauses: is_prime_helper + largest_prime_factor + main)
FORMAT_B_PROGRAMS["059"] = {
    "includes": ["#include <stdio.h>"],
    "programs": [
        None,
        [{"clause_id": "prime_helper",
          "code": "int prime_helper(int n) {\n    if(n<2) return 0;\n    for(int i=2;i*i<=n;i++) if(n%i==0) return 0;\n    return 1;\n}"},
         {"clause_id": "lpf",
          "code": "int lpf(int n) {\n    int best=-1;\n    for(int i=2;i<=n;i++) if(n%i==0&&prime_helper(i)) best=i;\n    return best;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int n;\n    scanf(\"%d\",&n);\n    printf(\"%d\\n\",lpf(n));\n    return 0;\n}"}],
        [{"clause_id": "is_prime_check",
          "code": "int is_prime_check(int v) {\n    if(v<=1) return 0;\n    int d=2;\n    while(d*d<=v){if(v%d==0)return 0;d++;}\n    return 1;\n}"},
         {"clause_id": "max_prime_factor",
          "code": "int max_prime_factor(int n) {\n    int largest=-1;\n    int f=2;\n    while(f<=n){if(n%f==0&&is_prime_check(f))largest=f;f++;}\n    return largest;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int n;\n    scanf(\"%d\",&n);\n    printf(\"%d\\n\",max_prime_factor(n));\n    return 0;\n}"}],
        [{"clause_id": "test_prime",
          "code": "int test_prime(int x) {\n    if(x<2) return 0;\n    for(int k=2;(long long)k*k<=x;k++) if(x%k==0) return 0;\n    return 1;\n}"},
         {"clause_id": "biggest_prime_factor",
          "code": "int biggest_prime_factor(int n) {\n    int big=-1;\n    for(int p=2;p<=n;p++) if(n%p==0&&test_prime(p)) big=p;\n    return big;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int n;\n    scanf(\"%d\",&n);\n    printf(\"%d\\n\",biggest_prime_factor(n));\n    return 0;\n}"}],
        [{"clause_id": "primality_test",
          "code": "int primality_test(int n) {\n    if(n<2) return 0;\n    for(int i=2;i*i<=n;i++) if(n%i==0) return 0;\n    return 1;\n}"},
         {"clause_id": "greatest_prime_factor",
          "code": "int greatest_prime_factor(int n) {\n    int res=-1;\n    int i=2;\n    while(i<=n){if(n%i==0&&primality_test(i))res=i;i++;}\n    return res;\n}"},
         {"clause_id": "main",
          "code": "int main() {\n    int n;\n    scanf(\"%d\",&n);\n    printf(\"%d\\n\",greatest_prime_factor(n));\n    return 0;\n}"}],
    ]
}

# ============================================================
# MAIN PROCESSING LOGIC
# ============================================================

def make_program(prog_id, clauses, includes):
    prog = {"id": prog_id, "clauses": [], "includes": includes}
    for c in clauses:
        prog["clauses"].append({
            "clause_id": c["clause_id"],
            "code": c["code"],
            "shared_variables": {}
        })
    return prog

def process_format_a(folder_path, prob_key, data):
    """Add prog3, prog4, prog5 to existing programs list."""
    extra = ADDITIONAL_PROGRAMS.get(prob_key)
    if extra is None:
        print(f"  WARNING: No additional programs defined for {prob_key}")
        return data
    existing = data["programs"]
    # Only keep prog1 and prog2
    result = [p for p in existing if p["id"] in ("prog1", "prog2")]
    for i, prog_data in enumerate(extra):
        prog_id = f"prog{i+3}"
        prog = make_program(prog_id, prog_data["clauses"], prog_data["includes"])
        result.append(prog)
    data["programs"] = result
    return data

def process_format_b(folder_path, prob_key, data):
    """Convert flat clauses format to programs format with 5 programs."""
    flat_clauses = data["clauses"]
    prog_data = FORMAT_B_PROGRAMS.get(prob_key)
    if prog_data is None:
        print(f"  WARNING: No programs defined for format-B problem {prob_key}")
        return data

    includes = prog_data["includes"]
    all_programs_list = prog_data["programs"]  # index 0 = None (prog1 from flat), 1-4 = prog2-prog5

    # Build prog1 from the existing flat clauses
    prog1_clauses = []
    for fc in flat_clauses:
        # Determine clause_id: last clause is main, others use function name from code
        code = fc["code"]
        # Extract function name from code (first word before '(')
        # Use a heuristic: split on newline, find first line with '('
        clause_id = "main"
        lines = code.strip().split('\n')
        for line in lines:
            line = line.strip()
            if '(' in line and not line.startswith('//') and not line.startswith('#'):
                # Extract identifier before '('
                import re
                m = re.match(r'[\w\s\*]*?\b(\w+)\s*\(', line)
                if m:
                    fname = m.group(1)
                    if fname not in ('if', 'for', 'while', 'return', 'printf', 'scanf',
                                     'strcmp', 'strcpy', 'strlen', 'strstr', 'fgets',
                                     'strcspn', 'strtok', 'putchar'):
                        clause_id = fname
                        break
        prog1_clauses.append({"clause_id": clause_id, "code": code})

    result_programs = []
    result_programs.append(make_program("prog1", prog1_clauses, includes))

    for i, clauses in enumerate(all_programs_list[1:], start=2):
        prog = make_program(f"prog{i}", clauses, includes)
        result_programs.append(prog)

    return {"programs": result_programs}

def main():
    problems_000_039 = [
        "000", "001", "002", "003", "004", "005", "006", "007", "008", "009",
        "010", "011", "012", "013", "014", "015", "016", "017", "018", "019",
        "020", "021", "022", "023", "024", "025", "026", "027", "028", "029",
        "030", "031",       "033", "034", "035", "036", "037",       "039",
        # 032 and 038 are skipped (don't exist)
    ]

    problems_040_059 = [
        "040", "041", "042", "043", "044", "045", "046", "047", "048", "049",
              "051", "052", "053", "054", "055", "056", "057", "058", "059",
        # 050 is skipped (doesn't exist)
    ]

    modified = []
    skipped = []

    # Process format-A (000-039)
    for prob_key in problems_000_039:
        # Find the folder
        matching = [d for d in os.listdir(BASE_DIR)
                    if d.startswith(prob_key + "_") and os.path.isdir(os.path.join(BASE_DIR, d))]
        if not matching:
            print(f"Folder for {prob_key} not found, skipping.")
            skipped.append(prob_key)
            continue
        folder = matching[0]
        sol_path = os.path.join(BASE_DIR, folder, "solutions.json")
        if not os.path.exists(sol_path):
            print(f"solutions.json not found in {folder}, skipping.")
            skipped.append(prob_key)
            continue

        with open(sol_path, 'r') as f:
            data = json.load(f)

        if "programs" not in data:
            print(f"  {folder}: Expected programs format but got something else. Skipping.")
            skipped.append(prob_key)
            continue

        # Check if already has 5 programs
        if len(data["programs"]) >= 5:
            print(f"  {folder}: Already has {len(data['programs'])} programs, skipping.")
            skipped.append(prob_key)
            continue

        print(f"Processing format-A: {folder}")
        new_data = process_format_a(sol_path, prob_key, data)
        with open(sol_path, 'w') as f:
            json.dump(new_data, f, indent=2)
        modified.append(folder)
        print(f"  -> Written {len(new_data['programs'])} programs.")

    # Process format-B (040-059)
    for prob_key in problems_040_059:
        matching = [d for d in os.listdir(BASE_DIR)
                    if d.startswith(prob_key + "_") and os.path.isdir(os.path.join(BASE_DIR, d))]
        if not matching:
            print(f"Folder for {prob_key} not found, skipping.")
            skipped.append(prob_key)
            continue
        folder = matching[0]
        sol_path = os.path.join(BASE_DIR, folder, "solutions.json")
        if not os.path.exists(sol_path):
            print(f"solutions.json not found in {folder}, skipping.")
            skipped.append(prob_key)
            continue

        with open(sol_path, 'r') as f:
            data = json.load(f)

        # Check if already converted
        if "programs" in data and len(data["programs"]) >= 5:
            print(f"  {folder}: Already has {len(data['programs'])} programs, skipping.")
            skipped.append(prob_key)
            continue

        if "clauses" not in data and "programs" not in data:
            print(f"  {folder}: Unknown format, skipping.")
            skipped.append(prob_key)
            continue

        print(f"Processing format-B: {folder}")
        new_data = process_format_b(sol_path, prob_key, data)
        with open(sol_path, 'w') as f:
            json.dump(new_data, f, indent=2)
        modified.append(folder)
        print(f"  -> Written {len(new_data['programs'])} programs.")

    print(f"\nDone. Modified {len(modified)} files:")
    for f in modified:
        print(f"  {f}")
    if skipped:
        print(f"\nSkipped {len(skipped)}: {skipped}")

if __name__ == "__main__":
    main()
