#include <stdio.h>

void flip_case(char *s) {
    for (int i = 0; s[i]; i++) {
        if (s[i] >= 'a' && s[i] <= 'z')
            printf("%c", s[i] - 32);
        else if (s[i] >= 'A' && s[i] <= 'Z')
            printf("%c", s[i] + 32);
        else
            printf("%c", s[i]);
    }
    printf("\n");
}

void run(void) {

    char s[1000];
    scanf("%s", s);
    flip_case(s);
}

int main() {
    run();
    return 0;
}

void swap_case(char *str) {
    for (int i = 0; str[i]; i++) {
        if (str[i] >= 'a' && str[i] <= 'z')
            printf("%c", str[i] - 32);
        else if (str[i] >= 'A' && str[i] <= 'Z')
            printf("%c", str[i] + 32);
        else
            printf("%c", str[i]);
    }
    printf("\n");
}

void invert_case(char *s) {
    for(int i=0;s[i];i++){if(s[i]>='a'&&s[i]<='z')printf("%c",s[i]-32);else if(s[i]>='A'&&s[i]<='Z')printf("%c",s[i]+32);else printf("%c",s[i]);}
    printf("\n");
}

void toggle_case(char *str) {
    int i=0;
    while(str[i]){char c=str[i];if(c>='a'&&c<='z')printf("%c",c-32);else if(c>='A'&&c<='Z')printf("%c",c+32);else printf("%c",c);i++;}
    printf("\n");
}

void switch_case(char *w) {
    for(int k=0;w[k];k++){if(w[k]>='a'&&w[k]<='z')putchar(w[k]-32);else if(w[k]>='A'&&w[k]<='Z')putchar(w[k]+32);else putchar(w[k]);}
    putchar('\n');
}
