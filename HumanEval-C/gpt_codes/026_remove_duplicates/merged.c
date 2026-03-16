#include <stdio.h>

void remove_dups(int *arr, int n) {
    int unique[1000], count = 0;
    for (int i = 0; i < n; i++) {
        int found = 0;
        for (int j = 0; j < count; j++) {
            if (unique[j] == arr[i]) {
                found = 1;
                break;
            }
        }
        if (!found) unique[count++] = arr[i];
    }
    for (int i = 0; i < count; i++) {
        printf("%d", unique[i]);
        if (i < count-1) printf(" ");
    }
    printf("\n");
}

int main(void) {
    int n;
    scanf("%d", &n);
    int arr[n];
    for (int i = 0; i < n; i++) scanf("%d", &arr[i]);
    remove_dups(arr, n);
    return 0;
}

void unique_only(int *data, int size) {
    int result[1000], num = 0;
    for (int i = 0; i < size; i++) {
        int exists = 0;
        for (int j = 0; j < num; j++) {
            if (result[j] == data[i]) {
                exists = 1;
                break;
            }
        }
        if (!exists) result[num++] = data[i];
    }
    for (int i = 0; i < num; i++) {
        printf("%d", result[i]);
        if (i < num-1) printf(" ");
    }
    printf("\n");
}

void dedup(int *arr, int n) {
    int seen[1000],cnt=0;
    for (int i=0;i<n;i++){int f=0;for(int j=0;j<cnt;j++)if(seen[j]==arr[i]){f=1;break;}if(!f)seen[cnt++]=arr[i];}
    for (int i=0;i<cnt;i++){printf("%d",seen[i]);if(i<cnt-1)printf(" ");}
    printf("\n");
}

void filter_seen(int *nums, int sz) {
    int buf[1000],cnt=0;
    for (int i=0;i<sz;i++){int dup=0;for(int k=0;k<cnt;k++)if(buf[k]==nums[i]){dup=1;break;}if(!dup)buf[cnt++]=nums[i];}
    for (int i=0;i<cnt;i++){if(i>0)printf(" ");printf("%d",buf[i]);}
    printf("\n");
}

void no_repeats(int *data, int len) {
    int out[1000],n=0;
    int i=0;
    while(i<len){int present=0;for(int k=0;k<n;k++)if(out[k]==data[i]){present=1;break;}if(!present)out[n++]=data[i];i++;}
    for(int i=0;i<n;i++){if(i)printf(" ");printf("%d",out[i]);}
    printf("\n");
}
