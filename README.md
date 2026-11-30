# An Investigation into the Elliptic-Curve Discrete Logarithm Problem
Author: Jasmine Mlaheg
## Overview
This project intends to explore the mathematics behind elliptic-curve cryptography and investigate the elliptic-curve discrete logarithm problem. In this project, I focus on elliptic curves over prime fields, but I also explore Koblitz curves and similar structures. 

Although it is currently unfinished, the intention with this project is to display the mathematical properties of elliptic curves and similar groups via Python and C. I have started by implementing a prime-field elliptic curve in Python, and implementing basic point operations in a way that stays true to its mathematical structure. I plan to compare algorithms, and analyse the effects on time and space that each of the two programming languages bring. I will then expand this project to curves of characteristic 2, and investigate known methods of solving the ECDLP.

### A summary on elliptic-curves
An elliptic curve over the field $$\bbfont{F}$$ is a curve plotted by a special form of Weierstrass equation. This is given by
$$ y^{2} = x^{3} + ax + b $$.
We also require that the curve has distinct roots, i.e.
$$ \delta = 4a^{3} + 27b^{2}$$ is nonzero. 

## Findings
## Gallery
![a very adorable plot of secp256k1](test.png)
## License
This project is licensed under the Gnu General Public License 3.0 (GPL) - see ``LICENSE``.
