# Exploring Elliptic Curves (and their friends)
Author: Jasmine Ml1
## Overview
This project intends to explore the mathematics behind elliptic-curve cryptography and investigate the elliptic-curve discrete logarithm problem. In this project, I focus on elliptic curves over prime fields, but I also intend to explore Koblitz curves and similar structures in the future. 

The intention with this project is to display the mathematical properties of elliptic curves and similar groups via Python and C. I have started by implementing a finished prime-field elliptic curve class in Python, and implementing point operations in a way that stays true to its mathematical structure. I have also implemented methods that solve the Discrete Logarithm Problem, notable solutions being Pohlig-Hellman and Baby-step Giant-step.

Later in this project, I plan to benchmark DLP methods by runtime and memory, against a control (brute force). I am also working on a C implementation (this has little practical purpose, I just want to practise writing big C programs lol)

The LaTeX report is presently unfinished, but you can read its current progress [*here*](report/report.pdf).

## Usage
This repository requires Python 3.14.10 or later.

To use, you can load the Curve class into your own program. But please do not use it for real cryptography, this is only a pet project, and there are libraries for this purpose.
## Key Results
Coming soon!
## Limitations
The current point order calculation, which uses the Hasse interval, is very flawed (currently O(√n) time). Unfortunately this severely bottlenecks the Pohlig-Hellman algorithm which is meant to solve the ECDLP very quickly for smooth points. Hopefully I will come up with a way to fix this that does not involve Schoof's.
## License
This project is licensed under the Gnu General Public License 3.0 (GPL) - see ``LICENSE``.
