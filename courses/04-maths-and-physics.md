# Maths and physics

## The Lorentz Factor
> The single number that says how much time and length change between moving observers.
<!-- visual: lorentz -->

### The idea
Einstein’s 1905 special relativity rests on two postulates: the laws of physics are the same in all steadily moving frames, and light in vacuum has the same speed c for all of them. Something else must then give: time and length.

The factor is **γ = 1 / √(1 − v²/c²)**.

**Where it comes from.** A light clock bounces a pulse between mirrors a height d apart. At rest one tick takes t₀ = 2d/c. Seen moving, the light takes a slanted, longer path: (c t/2)² = (v t/2)² + d². Solve for t and you get t = γ t₀. Moving clocks run slow.

Also: length along the motion shrinks to L/γ; momentum is γmv; total energy is γmc², so kinetic energy is (γ−1)mc². As v approaches c, γ grows without limit, so a massive object cannot reach c.

Values: 0.1c gives 1.005; 0.6c gives 1.25; 0.866c gives 2; 0.99c gives 7.09.

### Examples
1. **Muons.** Made about 15 km up, living 2.2 µs at rest. At 0.998c they would cover only 660 m without dilation. With γ near 15.8 they cover about 10 km, and they reach the ground.
2. **GPS.** Satellite speed slows their clocks about 7 µs a day; weaker gravity speeds them about 45. Engineers correct the net 38.
3. **Everyday.** At highway speed γ differs from 1 by about one part in 100 trillion.

### Where people go wrong
Thinking the moving person feels slowed. In their own frame everything is normal.

### Problems
**Q1.** Find γ at 0.8c.
**A1.** 1/√0.36 = 5/3.
**Q2.** A ship at 0.8c goes 8 light-years. Earth time and ship time?
**A2.** 10 years; 10 ÷ 5/3 = 6 years.
**Q3.** Speed for γ = 2?
**A3.** v = c√3/2, about 0.866c.
**Q4.** Kinetic energy of 1 kg at 0.6c?
**A4.** 0.25 × 9 × 10<sup>16</sup> = 2.25 × 10<sup>16</sup> J.

### Key points
- γ from constant light speed
- Time stretches, length shrinks
- c is a limit for massive things

### Flashcards
- Formula? :: γ = 1/√(1 − v²/c²).
- γ at 0.6c? :: 1.25.
- Kinetic energy? :: (γ − 1)mc².
- Everyday evidence? :: GPS clock corrections.

### Further study
- Book: Rolf Nevanlinna, *Space, Time and Relativity*.
- Book: Einstein, *Relativity: The Special and the General Theory*.

## The Brachistochrone Problem
> Which track gets a sliding bead from A to B fastest? Not the straight one.
<!-- visual: brach -->

### The idea
Greek for “shortest time”. Johann Bernoulli challenged Europe’s mathematicians in 1696. Newton, Leibniz, Jakob Bernoulli and l’Hôpital solved it. The answer is a **cycloid**, the path of a point on the rim of a rolling wheel: x = r(θ − sin θ), y = r(1 − cos θ), with y measured downward.

Why: a steep start buys speed early, and the longer path is repaid by travelling faster along most of it. Bernoulli’s trick treated the bead like light through layers: speed at depth y is √(2gy), and the fastest path obeys the bending rule sin(angle)/speed = constant (Snell’s law). This style of question grew into the **calculus of variations**, central to physics and structural analysis.

The cycloid is also the **tautochrone**: beads released from any height on it reach the bottom in the same time (frictionless).

### Examples
1. **Numbers.** r = 1 m, from the start to (3.14 m, 2 m down): cycloid 1.00 s; straight ramp 1.19 s.
2. **Huygens** used the equal-time property in pendulum clock design.
3. **Architecture.** Louis Kahn’s Kimbell Art Museum has vaults shaped on a cycloid, a use of the curve’s form rather than its speed.

### Where people go wrong
“Shortest distance means shortest time.” Galileo guessed a circular arc: better than a line, still not best.

### Problems
**Q1.** Time on the cycloid to its lowest point is π√(r/g). Compute for r = 1 m, g = 9.81.
**A1.** About 1.00 s.
**Q2.** Length of the straight ramp to (π, 2)?
**A2.** √(π² + 4) = 3.72 m.
**Q3.** Its time? Acceleration is g × 2/3.72.
**A3.** a = 5.27; t = √(2 × 3.72/5.27) = 1.19 s.

### Key points
- Fastest is a cycloid
- Trade a longer path for early speed
- Birth of a major mathematical method

### Flashcards
- Who posed it? :: Johann Bernoulli, 1696.
- The curve? :: Cycloid.
- Tautochrone property? :: Same descent time from any height.
- Physics analogy used? :: Light bending between layers.

### Further study
- Book: Paul Nahin, *When Least Is Best*.
- Search: Vsauce and 3Blue1Brown videos on the brachistochrone.

## The Collatz Conjecture
> Halve if even, triple and add one if odd. Do you always reach 1?
<!-- visual: collatz -->

### The idea
Start with 6: 6, 3, 10, 5, 16, 8, 4, 2, 1. The conjecture (Lothar Collatz, 1937) says **every** positive whole number ends at 1. It has been checked by computer up to 2<sup>71</sup> (David Barina, 2025). Checking is not proving: the first counterexample could lie beyond.

Why hard: the sequence jumps unpredictably. A rough argument says that after each odd step you halve, so steps multiply by about 3/2 or 1/2, and on average by √(3/4), less than 1. So numbers “should” shrink. But an average says nothing certain about every single number.

Best partial result: Terence Tao showed that **almost all** starting values eventually get close to small values relative to where they began, in a precise statistical sense. That is not “all”, and not “reaches 1”.

### Examples
1. **7** takes 16 steps to 1.
2. **27** takes 111 steps and climbs to 9,232.
3. **A cousin.** With 3n − 1, the number 5 loops: 5, 14, 7, 20, 10, 5. So small changes to the rule change everything.

### Where people go wrong
“Trillions of cases, so it is true.”

### Problems
**Q1.** Write the sequence for 7.
**A1.** 7, 22, 11, 34, 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, 4, 2, 1.
**Q2.** Why is 3n + 1 always even when n is odd?
**A2.** Odd × 3 is odd; plus 1 is even.
**Q3.** What two kinds of counterexample could exist?
**A3.** A sequence that grows without bound, or a loop not containing 1.

### Key points
- Simple rule, open problem
- Verified far, not proved
- Heuristic averages are not proof

### Flashcards
- The rule? :: n/2 if even, 3n+1 if odd.
- Steps for 27? :: 111.
- Verified up to? :: 2 to the power 71.
- Tao’s result covers? :: Almost all numbers, not all.

### Further study
- Paper: Jeffrey Lagarias, “The 3x+1 problem and its generalizations” (1985).
- Search: Veritasium, “The Simplest Math Problem No One Can Solve”.

## Belphegor’s Prime
> 1000000000000066600000000000001: a palindrome, a prime and a showman’s name.

### The idea
It is a 1, thirteen zeros, 666, thirteen zeros and a 1: **31 digits**. As a formula: 10<sup>30</sup> + 666 × 10<sup>14</sup> + 1. It reads the same backwards (**palindrome**) and has no divisors but 1 and itself (**prime**). Harvey Dubner is credited with finding it; Clifford Pickover named it after Belphegor, a demon.

The spooky features (13 zeros, 666) are how we **write** it in base ten. In another base the pattern vanishes; primality does not.

Testing it by trying divisors would mean going up to its square root, about 10<sup>15</sup>. Computers use far faster **probabilistic** and proving methods such as Miller–Rabin.

### Examples
1. **Small relative.** 16661 is also prime.
2. **A theorem.** Every palindrome with an even number of digits is divisible by 11, so apart from 11 none is prime.
3. **1001** = 7 × 11 × 13.

### Where people go wrong
Reading meaning into patterns that depend on notation.

### Problems
**Q1.** Why does Belphegor’s number have an odd digit count, as a prime palindrome above 11 must?
**A1.** 1 + 13 + 3 + 13 + 1 = 31.
**Q2.** Show 1221 is divisible by 11.
**A2.** 11 × 111 = 1221.
**Q3.** To prove 16661 prime by trial, up to which number must you test?
**A3.** 129, its square root rounded down; primes only are enough.

### Key points
- 31-digit palindromic prime
- Name and lore are human additions
- Trial division fails at scale

### Flashcards
- Digits? :: 31.
- Who named it? :: Clifford Pickover.
- Even-length palindromes? :: Divisible by 11.
- Is 666 mathematically special here? :: It is a feature of base-ten writing.

### Further study
- Book: Pickover, *The Math Book*.
- Lab: ask an AI for Python that tests it, then check the code.
