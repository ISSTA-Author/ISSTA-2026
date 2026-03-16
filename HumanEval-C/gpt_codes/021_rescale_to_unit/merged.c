#include <stdio.h>

void rescale(double *arr, int n) {
    double min_val = arr[0], max_val = arr[0];
    for (int i = 1; i < n; i++) {
        if (arr[i] < min_val) min_val = arr[i];
        if (arr[i] > max_val) max_val = arr[i];
    }
    double range = max_val - min_val;
    for (int i = 0; i < n; i++) {
        printf("%f", (arr[i] - min_val) / range);
        if (i < n-1) printf(" ");
    }
    printf("\n");
}

void run(void) {

    int n;
    scanf("%d", &n);
    double arr[n];
    for (int i = 0; i < n; i++) scanf("%lf", &arr[i]);
    rescale(arr, n);
}

int main() {
    run();
    return 0;
}

void normalize(double *values, int count) {
    double minimum = values[0], maximum = values[0];
    for (int i = 1; i < count; i++) {
        if (values[i] < minimum) minimum = values[i];
        if (values[i] > maximum) maximum = values[i];
    }
    double span = maximum - minimum;
    for (int i = 0; i < count; i++) {
        printf("%f", (values[i] - minimum) / span);
        if (i < count-1) printf(" ");
    }
    printf("\n");
}

void unit_scale(double *arr, int n) {
    double lo=arr[0], hi=arr[0];
    for (int i=1;i<n;i++){if(arr[i]<lo)lo=arr[i];if(arr[i]>hi)hi=arr[i];}
    double r=hi-lo;
    for (int i=0;i<n;i++){printf("%f",(arr[i]-lo)/r);if(i<n-1)printf(" ");}
    printf("\n");
}

void minmax_scale(double *v, int cnt) {
    double mn=v[0], mx=v[0];
    for (int i=1;i<cnt;i++){if(v[i]<mn)mn=v[i];if(v[i]>mx)mx=v[i];}
    double span=mx-mn;
    for (int i=0;i<cnt;i++){printf("%f",(v[i]-mn)/span);if(i<cnt-1)printf(" ");}
    printf("\n");
}

void normalize_range(double *data, int sz) {
    double a=data[0], b=data[0];
    for (int i=1;i<sz;i++){if(data[i]<a)a=data[i];if(data[i]>b)b=data[i];}
    double d=b-a;
    for (int i=0;i<sz;i++){printf("%f",(data[i]-a)/d);if(i<sz-1)printf(" ");}
    printf("\n");
}
