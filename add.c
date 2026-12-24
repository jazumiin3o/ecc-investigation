#include <stdio.h>
#include <stdint.h>
#include <math.h>

typedef struct Point {
	uint64_t x;
	uint64_t y;
	uint8_t inf;
} Point;

uint8_t compare_points(struct Point P1, struct Point P2) {
	if (P1.inf != P2.inf) {return 0;}

	else if (P1.x == P2.x && P1.y == P2.y && P1.inf == 0) {return 1;}
	
	return 0;
}

uint64_t modular_inverse(uint64_t n, uint64_t p) {
	return 0;
}

struct Point add(struct Point P1, struct Point P2, uint64_t a, uint64_t b, uint64_t p) {
	uint64_t w;
	const struct Point inf = {0,0,1};

	if (P1.inf == 1) {return P2;}
	else if (P2.inf == 1) {return P1;}
	
	/* Point{0,0,1} will be my infinity point, but any Point P with P.inf = 1 will work */
	if (compare_points(P1, P2) == 0) {
		if (P1.x == P2.x) {return inf;}
		else {w = (P1.y - P2.y) * modular_inverse(P1.x - P2.x, p);}
	}
	else if (compare_points(P1, P2) != 0) {
		if (P1.y == 0) {return inf;}
		else {w = (3 * pow(P1.x, 2) + a) * modular_inverse(2 * P1.y, p);}
	}

	uint64_t x = pow(w, 2) - P1.x - P2.x;
	uint64_t y = w * (P1.x - x) - P1.y;

	struct Point res = {x%p, y%p, 0};

	return res;
}

int main(int argc, char *argv[]) {
	Point EXAMPLE =  {1,1,1};
	printf("%d\n", EXAMPLE.inf);

    	return 0;
}

