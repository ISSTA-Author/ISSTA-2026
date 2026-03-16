#include <stdio.h>

void filter_prefix(char strs[][100], int n, char *prefix) {
    int first = 1;
    int plen = 0;
    while (prefix[plen]) plen++;
    for (int i = 0; i < n; i++) {
        int match = 1;
        for (int j = 0; j < plen; j++) {
            if (strs[i][j] != prefix[j]) {
                match = 0;
                break;
            }
        }
        if (match) {
            if (!first) printf(" ");
            printf("%s", strs[i]);
            first = 0;
        }
    }
    printf("\n");
}

void run(void) {

    int n;
    char prefix[100];
    scanf("%d %s", &n, prefix);
    char strs[n][100];
    for (int i = 0; i < n; i++) scanf("%s", strs[i]);
    filter_prefix(strs, n, prefix);
}

int main() {
    run();
    return 0;
}

void find_with_prefix(char words[][100], int count, char *start) {
    int found = 0;
    int start_len = 0;
    while (start[start_len]) start_len++;
    for (int i = 0; i < count; i++) {
        int matches = 1;
        for (int j = 0; j < start_len; j++) {
            if (words[i][j] != start[j]) {
                matches = 0;
                break;
            }
        }
        if (matches) {
            if (found > 0) printf(" ");
            printf("%s", words[i]);
            found++;
        }
    }
    printf("\n");
}

void starts_with_prefix(char strs[][100], int n, char *pre) {
    int plen=0;while(pre[plen])plen++;
    int first=1;
    for(int i=0;i<n;i++){int ok=1;for(int j=0;j<plen;j++)if(strs[i][j]!=pre[j]){ok=0;break;}if(ok){if(!first)printf(" ");printf("%s",strs[i]);first=0;}}
    printf("\n");
}

void has_prefix(char ws[][100], int cnt, char *pfx) {
    int pl=0;while(pfx[pl])pl++;
    int found=0;
    for(int i=0;i<cnt;i++){int m=1;for(int j=0;j<pl;j++)if(ws[i][j]!=pfx[j]){m=0;break;}if(m){if(found>0)printf(" ");printf("%s",ws[i]);found++;}}
    printf("\n");
}

void prefix_match(char arr[][100], int sz, char *pfx) {
    int pl=0;while(pfx[pl])pl++;
    int cnt=0;
    for(int i=0;i<sz;i++){int ok=1;for(int k=0;k<pl;k++)if(arr[i][k]!=pfx[k]){ok=0;break;}if(ok){if(cnt)printf(" ");printf("%s",arr[i]);cnt++;}}
    printf("\n");
}
