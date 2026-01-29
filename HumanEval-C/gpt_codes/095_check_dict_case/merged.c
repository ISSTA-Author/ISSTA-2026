#include <ctype.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int check_dict_case(const char *dict) {
    if (strlen(dict) == 0) return 0;
    int has_upper = 0, has_lower = 0;
    for (int i = 0; dict[i]; i++) {
        if (isupper(dict[i])) has_upper = 1;
        if (islower(dict[i])) has_lower = 1;
    }
    return (has_upper && !has_lower) || (has_lower && !has_upper);
}

void run(void) {

    char dict[10000];
    fgets(dict, sizeof(dict), stdin);
    dict[strcspn(dict, "\n")] = 0;
    printf("%s\n", check_dict_case(dict) ? "True" : "False");
}

int main() {
    run();
    return 0;
}
