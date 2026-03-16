#include <stdio.h>

void common(int* arr1, int n1, int* arr2, int n2, int* result, int* count) {
    *count = 0;
    for (int i = 0; i < n1; i++) {
        for (int j = 0; j < n2; j++) {
            if (arr1[i] == arr2[j]) {
                int found = 0;
                for (int k = 0; k < *count; k++) {
                    if (result[k] == arr1[i]) {
                        found = 1;
                        break;
                    }
                }
                if (!found) result[(*count)++] = arr1[i];
                break;
            }
        }
    }
    for (int i = 0; i < *count - 1; i++) {
        for (int j = 0; j < *count - i - 1; j++) {
            if (result[j] > result[j + 1]) {
                int temp = result[j];
                result[j] = result[j + 1];
                result[j + 1] = temp;
            }
        }
    }
}

int main() {
    int n1, n2;
    scanf("%d", &n1);
    int arr1[n1];
    for (int i = 0; i < n1; i++) scanf("%d", &arr1[i]);
    scanf("%d", &n2);
    int arr2[n2];
    for (int i = 0; i < n2; i++) scanf("%d", &arr2[i]);
    int result[100];
    int count;
    common(arr1, n1, arr2, n2, result, &count);
    for (int i = 0; i < count; i++) {
        if (i > 0) printf(" ");
        printf("%d", result[i]);
    }
    printf("\n");
    return 0;
}

void find_common(int *a, int na, int *b, int nb, int *res, int *cnt) {
    *cnt=0;
    for(int i=0;i<na;i++) for(int j=0;j<nb;j++) if(a[i]==b[j]){
        int dup=0;for(int k=0;k<*cnt;k++) if(res[k]==a[i]){dup=1;break;}
        if(!dup) res[(*cnt)++]=a[i];break;
    }
    for(int i=0;i<*cnt-1;i++) for(int j=0;j<*cnt-i-1;j++) if(res[j]>res[j+1]){int t=res[j];res[j]=res[j+1];res[j+1]=t;}
}

void intersect_sorted(int *x, int nx, int *y, int ny, int *out, int *sz) {
    *sz=0;
    for(int i=0;i<nx;i++) for(int j=0;j<ny;j++) if(x[i]==y[j]){
        int found=0;for(int k=0;k<*sz;k++) if(out[k]==x[i]){found=1;break;}
        if(!found) out[(*sz)++]=x[i];break;
    }
    for(int i=0;i<*sz-1;i++) for(int j=i+1;j<*sz;j++) if(out[i]>out[j]){int t=out[i];out[i]=out[j];out[j]=t;}
}

void shared_elements(int *p, int np, int *q, int nq, int *r, int *nr) {
    *nr=0;
    for(int i=0;i<np;i++) for(int j=0;j<nq;j++) if(p[i]==q[j]){
        int dup=0;for(int k=0;k<*nr;k++) if(r[k]==p[i]){dup=1;break;}
        if(!dup) r[(*nr)++]=p[i];break;
    }
    for(int i=0;i<*nr-1;i++) for(int j=i+1;j<*nr;j++) if(r[i]>r[j]){int t=r[i];r[i]=r[j];r[j]=t;}
}

void common_vals(int *a, int na, int *b, int nb, int *res, int *cnt) {
    *cnt=0;
    for(int i=0;i<na;i++) for(int j=0;j<nb;j++) if(a[i]==b[j]){
        int in=0;for(int k=0;k<*cnt;k++) if(res[k]==a[i]){in=1;break;}
        if(!in) res[(*cnt)++]=a[i];break;
    }
    int i=0;
    while(i<*cnt-1){int j=0;while(j<*cnt-i-1){if(res[j]>res[j+1]){int t=res[j];res[j]=res[j+1];res[j+1]=t;}j++;}i++;}
}
