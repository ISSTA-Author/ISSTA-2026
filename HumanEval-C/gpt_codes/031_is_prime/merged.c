#include <stdio.h>

int is_prime(int n) {
    if (n < 2) return 0;
    for (int i = 2; i * i <= n; i++) {
        if (n % i == 0) return 0;
    }
    return 1;
}

int main(void) {
    int n;
    scanf("%d", &n);
    printf("%d\n", is_prime(n));
    return 0;
}

int check_prime(int num) {
    if (num <= 1) return 0;
    for (int i = 2; i * i <= num; i++) {
        if (num % i == 0) return 0;
    }
    return 1;
}

int prime_test(int n) {
    if(n<2) return 0;
    for(int i=2;i*i<=n;i++) if(n%i==0) return 0;
    return 1;
}

int is_prime_num(int v) {
    if(v<=1) return 0;
    int d=2;
    while(d*d<=v){if(v%d==0)return 0;d++;}
    return 1;
}

int test_primality(int x) {
    if(x<2) return 0;
    for(int k=2;(long long)k*k<=x;k++) if(x%k==0) return 0;
    return 1;
}
