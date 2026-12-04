#include <stdio.h>
#include <stdint.h>

typedef struct Point {
	uint64_t x;
	uint64_t y;
	uint8_t inf;
} Point;

struct Point add(struct Point P1, struct Point P2, uint64_t a, uint64_t b, uint64_t p) {
	if (P1.inf == 1) {
		return P2;
	}
	else if (P2.inf == 1) {
		return P1;
	}
	return P1;
}

int main(int argc, char *argv) {
	Point EXAMPLE =  {1,1,1};
	printf("%d\n", EXAMPLE.inf);

    	return 0;
}

