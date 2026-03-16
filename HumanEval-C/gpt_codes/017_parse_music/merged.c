#include <stdio.h>

void parse_notes(char *s) {
    int i = 0, first = 1;
    while (s[i]) {
        if (!first) printf(" ");
        first = 0;
        if (s[i] == 'o' && s[i+1] == '|' && s[i+2] == '|') {
            printf("4");
            i += 3;
        } else if (s[i] == 'o' && s[i+1] == '|') {
            printf("2");
            i += 2;
        } else if (s[i] == 'o') {
            printf("1");
            i++;
        } else if (s[i] == '.' && s[i+1] == '|') {
            printf("1");
            i += 2;
        } else {
            i++;
        }
    }
    printf("\n");
}

int main(void) {
    char s[1000];
    scanf("%[^\n]", s);
    parse_notes(s);
    return 0;
}

void convert_music(char *notation) {
    int idx = 0, first = 1;
    while (notation[idx]) {
        if (!first) printf(" ");
        first = 0;
        if (notation[idx] == 'o' && notation[idx+1] == '|' && notation[idx+2] == '|') {
            printf("4");
            idx += 3;
        } else if (notation[idx] == 'o' && notation[idx+1] == '|') {
            printf("2");
            idx += 2;
        } else if (notation[idx] == 'o') {
            printf("1");
            idx++;
        } else if (notation[idx] == '.' && notation[idx+1] == '|') {
            printf("1");
            idx += 2;
        } else {
            idx++;
        }
    }
    printf("\n");
}

void decode_notes(char *s) {
    int i = 0, first = 1;
    while (s[i]) {
        if (!first) printf(" ");
        first = 0;
        if (s[i]=='o' && s[i+1]=='|' && s[i+2]=='|') { printf("4"); i+=3; }
        else if (s[i]=='o' && s[i+1]=='|') { printf("2"); i+=2; }
        else if (s[i]=='o') { printf("1"); i++; }
        else if (s[i]=='.' && s[i+1]=='|') { printf("1"); i+=2; }
        else { first=1; i++; }
    }
    printf("\n");
}

void note_values(char *str) {
    int pos = 0, cnt = 0;
    while (str[pos]) {
        if (cnt > 0) printf(" ");
        if (str[pos]=='o' && str[pos+1]=='|' && str[pos+2]=='|') { printf("4"); pos+=3; cnt++; }
        else if (str[pos]=='o' && str[pos+1]=='|') { printf("2"); pos+=2; cnt++; }
        else if (str[pos]=='o') { printf("1"); pos++; cnt++; }
        else if (str[pos]=='.' && str[pos+1]=='|') { printf("1"); pos+=2; cnt++; }
        else pos++;
    }
    printf("\n");
}

void read_beats(char *notation) {
    int k = 0, first = 1;
    while (notation[k]) {
        if (!first) printf(" ");
        if (notation[k]=='o' && notation[k+1]=='|' && notation[k+2]=='|') { printf("4"); k+=3; first=0; }
        else if (notation[k]=='o' && notation[k+1]=='|') { printf("2"); k+=2; first=0; }
        else if (notation[k]=='o') { printf("1"); k++; first=0; }
        else if (notation[k]=='.' && notation[k+1]=='|') { printf("1"); k+=2; first=0; }
        else k++;
    }
    printf("\n");
}
