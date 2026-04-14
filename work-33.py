#include <iostream>
#include <cmath>
using namespace std;

// 1
float PowerA3(float x) {
    return x * x * x;
}

// 2
void PowerA234(float x, float &a2, float &a3, float &a4) {
    a2 = x * x;
    a3 = x * x * x;
    a4 = x * x * x * x;
}

// 3
void MEAN(float x, float y, float &arif, float &geom) {
    arif = (x + y) / 2;
    geom = sqrt(x * y);
}

// 4
void Triangle(float a, float &perimetr, float &yuza) {
    perimetr = 3 * a;
    yuza = (sqrt(3) / 4) * a * a;
}

// 5
void RectPS(int x1, int y1, int x2, int y2, int &p, int &s) {
    int a = abs(x2 - x1);
    int b = abs(y2 - y1);
    p = 2 * (a + b);
    s = a * b;
}

// 6
void DigitCountSum(int n, int &count, int &sum) {
    count = 0;
    sum = 0;
    while (n > 0) {
        sum += n % 10;
        n /= 10;
        count++;
    }
}

// 7
int InvertDigit(int n) {
    int rev = 0;
    while (n > 0) {
        rev = rev * 10 + (n % 10);
        n /= 10;
    }
    return rev;
}

// 8
int AddRightDigit(int k, int r) {
    return k * 10 + r;
}

// 9
void AddLeftDigit(int &k, int r) {
    int temp = k, d = 1;
    while (temp > 0) {
        d *= 10;
        temp /= 10;
    }
    k = r * d + k;
}

// 10
void Swap(int &a, int &b) {
    int temp = a;
    a = b;
    b = temp;
}

// 11
void Minmax(int &x, int &y) {
    if (x > y) Swap(x, y);
}

// 12
void SortInc3(int &a, int &b, int &c) {
    if (a > b) Swap(a, b);
    if (a > c) Swap(a, c);
    if (b > c) Swap(b, c);
}

// 13
void SortDec3(int &a, int &b, int &c) {
    if (a < b) Swap(a, b);
    if (a < c) Swap(a, c);
    if (b < c) Swap(b, c);
}

// 14
void ShiftRight3(int &a, int &b, int &c) {
    int temp = c;
    c = b;
    b = a;
    a = temp;
}

// 15
void ShiftLeft3(int &a, int &b, int &c) {
    int temp = a;
    a = b;
    b = c;
    c = temp;
}

int main() {
    // Test uchun kichik misol
    float a = 3;
    cout << "PowerA3: " << PowerA3(a) << endl;

    float a2, a3, a4;
    PowerA234(2, a2, a3, a4);
    cout << a2 << " " << a3 << " " << a4 << endl;

    float ar, ge;
    MEAN(4, 9, ar, ge);
    cout << ar << " " << ge << endl;

    int x = 123;
    cout << "Invert: " << InvertDigit(x) << endl;

    return 0;
}