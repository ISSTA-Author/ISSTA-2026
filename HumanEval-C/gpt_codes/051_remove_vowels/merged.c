#include <stdio.h>
#include <string.h>

void remove_vowels(char* str, char* result) {
    int j = 0;
    for (int i = 0; str[i]; i++) {
        char c = str[i];
        if (c != 'a' && c != 'e' && c != 'i' && c != 'o' && c != 'u' &&
            c != 'A' && c != 'E' && c != 'I' && c != 'O' && c != 'U') {
            result[j++] = c;
        }
    }
    result[j] = '\0';
}

int main() {
    char str[1000], result[1000];
    if (fgets(str, sizeof(str), stdin)) {
        str[strcspn(str, "\n")] = 0;
    } else {
        str[0] = 0;
    }
    remove_vowels(str, result);
    printf("%s\n", result);
    return 0;
}

void strip_vowels(char *s) {
    for(int i=0;s[i];i++){
        char c=s[i];
        if(c!='a'&&c!='e'&&c!='i'&&c!='o'&&c!='u'&&c!='A'&&c!='E'&&c!='I'&&c!='O'&&c!='U')
            printf("%c",c);
    }
    printf("\n");
}

void drop_vowels(char *str) {
    char vowels[]="aeiouAEIOU";
    int i=0;
    while(str[i]){
        int is_v=0;
        for(int k=0;vowels[k];k++) if(str[i]==vowels[k]){is_v=1;break;}
        if(!is_v) printf("%c",str[i]);
        i++;
    }
    printf("\n");
}

void consonants_only(char *w) {
    for(int k=0;w[k];k++){
        char c=w[k];
        if(c!='a'&&c!='e'&&c!='i'&&c!='o'&&c!='u'&&
           c!='A'&&c!='E'&&c!='I'&&c!='O'&&c!='U')
            putchar(c);
    }
    putchar('\n');
}

void filter_vowels(char *buf) {
    for(int i=0;buf[i];i++){
        char c=buf[i];
        if(strchr("aeiouAEIOU",c)==NULL) printf("%c",c);
    }
    printf("\n");
}
