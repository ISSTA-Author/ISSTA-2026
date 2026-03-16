#include <math.h>
#include <stdio.h>

void find_closest(double *arr, int n) {
    double min_diff = 1e9;
    int idx1 = 0, idx2 = 1;
    for (int i = 0; i < n-1; i++) {
        for (int j = i+1; j < n; j++) {
            double diff = fabs(arr[i] - arr[j]);
            if (diff < min_diff) {
                min_diff = diff;
                idx1 = i;
                idx2 = j;
            }
        }
    }
    if (arr[idx1] < arr[idx2])
        printf("%f %f\n", arr[idx1], arr[idx2]);
    else
        printf("%f %f\n", arr[idx2], arr[idx1]);
}

int main(void) {
    int n;
    scanf("%d", &n);
    double arr[n];
    for (int i = 0; i < n; i++) scanf("%lf", &arr[i]);
    find_closest(arr, n);
    return 0;
}

void get_pair(double *nums, int size) {
    double smallest_diff = 1e9;
    int a = 0, b = 1;
    for (int i = 0; i < size-1; i++) {
        for (int j = i+1; j < size; j++) {
            double d = fabs(nums[i] - nums[j]);
            if (d < smallest_diff) {
                smallest_diff = d;
                a = i;
                b = j;
            }
        }
    }
    if (nums[a] < nums[b])
        printf("%f %f\n", nums[a], nums[b]);
    else
        printf("%f %f\n", nums[b], nums[a]);
}

void closest_pair(double *arr, int n) {
    double best = 1e18;
    int a=0, b=1;
    for (int i=0;i<n-1;i++) for (int j=i+1;j<n;j++) { double d=fabs(arr[i]-arr[j]); if(d<best){best=d;a=i;b=j;} }
    if(arr[a]<arr[b]) printf("%f %f\n",arr[a],arr[b]);
    else printf("%f %f\n",arr[b],arr[a]);
}

void min_dist_pair(double *v, int sz) {
    double md = 1e18;
    int p=0, q=1;
    for (int i=0;i<sz-1;i++) for (int j=i+1;j<sz;j++) { double d=fabs(v[i]-v[j]); if(d<md){md=d;p=i;q=j;} }
    double lo=v[p], hi=v[q];
    if(lo>hi){double t=lo;lo=hi;hi=t;}
    printf("%f %f\n",lo,hi);
}

void nearest_two(double *nums, int cnt) {
    double min_d = 1e18;
    int x=0,y=1;
    for (int i=0;i<cnt;i++) for (int j=i+1;j<cnt;j++) { double d=fabs(nums[i]-nums[j]); if(d<min_d){min_d=d;x=i;y=j;} }
    if(nums[x]<=nums[y]) printf("%f %f\n",nums[x],nums[y]);
    else printf("%f %f\n",nums[y],nums[x]);
}
