#include <stdio.h>

double median(int* arr, int n) {
    int sorted[n];
    for (int i = 0; i < n; i++) sorted[i] = arr[i];
    for (int i = 0; i < n - 1; i++) {
        for (int j = 0; j < n - i - 1; j++) {
            if (sorted[j] > sorted[j + 1]) {
                int temp = sorted[j];
                sorted[j] = sorted[j + 1];
                sorted[j + 1] = temp;
            }
        }
    }
    if (n % 2 == 0) {
        return (sorted[n/2 - 1] + sorted[n/2]) / 2.0;
    }
    return sorted[n/2];
}

int main() {
    int n;
    scanf("%d", &n);
    int arr[n];
    for (int i = 0; i < n; i++) scanf("%d", &arr[i]);
    double result = median(arr, n);
    if (result == (int)result) {
        printf("%d\n", (int)result);
    } else {
        printf("%.1f\n", result);
    }
    return 0;
}

double find_median(int *arr, int n) {
    int s[n];
    for(int i=0;i<n;i++) s[i]=arr[i];
    for(int i=0;i<n-1;i++) for(int j=0;j<n-i-1;j++) if(s[j]>s[j+1]){int t=s[j];s[j]=s[j+1];s[j+1]=t;}
    if(n%2==0) return (s[n/2-1]+s[n/2])/2.0;
    return s[n/2];
}

double calc_median(int *v, int sz) {
    int tmp[sz];
    for(int i=0;i<sz;i++) tmp[i]=v[i];
    for(int i=0;i<sz-1;i++) for(int j=i+1;j<sz;j++) if(tmp[i]>tmp[j]){int t=tmp[i];tmp[i]=tmp[j];tmp[j]=t;}
    if(sz%2==0) return (tmp[sz/2-1]+tmp[sz/2])/2.0;
    return tmp[sz/2];
}

double middle_value(int *a, int n) {
    int b[n];
    for(int i=0;i<n;i++) b[i]=a[i];
    int i=0;
    while(i<n-1){int j=0;while(j<n-i-1){if(b[j]>b[j+1]){int t=b[j];b[j]=b[j+1];b[j+1]=t;}j++;}i++;}
    if(n%2==0) return (b[n/2-1]+b[n/2])/2.0;
    return b[n/2];
}

double get_median(int *nums, int cnt) {
    int cpy[cnt];
    for(int i=0;i<cnt;i++) cpy[i]=nums[i];
    for(int i=0;i<cnt-1;i++) for(int j=0;j<cnt-i-1;j++) if(cpy[j]>cpy[j+1]){int tmp=cpy[j];cpy[j]=cpy[j+1];cpy[j+1]=tmp;}
    if(cnt%2==0) return (cpy[cnt/2-1]+cpy[cnt/2])/2.0;
    return cpy[cnt/2];
}
