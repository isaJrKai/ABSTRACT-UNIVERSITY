# Logic and reasoning

## Syllogism
> Two premises, one conclusion: the oldest machine for checking whether something really follows.
<!-- visual: venn -->

### The idea
A **syllogism** is an argument with two premises and a conclusion, built from three terms. Aristotle set out the system in the *Prior Analytics* (4th century BCE), and it ruled logic for about two thousand years. The classic case: all humans are mortal; Socrates is human; so Socrates is mortal. “Mortal” is the **major term**, “Socrates” the **minor term**, and “human” the **middle term**. The middle term appears in both premises, never in the conclusion. It is the bridge.

Traditional syllogisms use four sentence shapes: **A** (all S are P), **E** (no S are P), **I** (some S are P) and **O** (some S are not P). Combine three of these in different arrangements and you get 256 possible forms. Only a handful are valid: 15 in modern logic, or 24 if you assume the categories are not empty.

### How to test one
**Validity** is about shape: if the premises were true, the conclusion could not be false. **Soundness** is validity plus premises that are actually true. “All fish can fly; a tilapia is a fish; so a tilapia can fly” is valid and unsound.

A term is **distributed** when a sentence says something about every member of it. “All S are P” distributes S; “No S are P” distributes both; “Some S are P” distributes neither; “Some S are not P” distributes P. A valid syllogism obeys these rules: the middle term is distributed at least once; a term distributed in the conclusion was distributed in its premise; two negative premises give nothing; and the conclusion is negative exactly when one premise is.

The fastest hand check is a **Venn diagram**. Draw three overlapping circles, shade out what the premises declare empty, mark an x where they say something exists, then see whether the conclusion is already drawn. If you have to add anything, the argument is invalid.

### Examples
1. **Valid (the form called Barbara).** All load-bearing walls must not be removed without support. This wall is load-bearing. So this wall must not be removed without support.
2. **Undistributed middle.** All cats are mammals. All dogs are mammals. So all dogs are cats. Both groups sit inside “mammals”, which says nothing about each other.
3. **Hidden syllogisms in daily talk.** “He studied abroad, so he must be competent.” The missing premise is “everyone who studied abroad is competent”. Say it out loud and it is plainly false. An argument with a silent premise is called an **enthymeme**.

### Where people go wrong
Judging by the conclusion. If the conclusion sounds right, we wave the logic through; this is called **belief bias**. A true conclusion can come out of a broken argument.

### Problems
**Q1.** All bridges are structures. Some structures are made of timber. So some bridges are made of timber. Valid?
**A1.** Invalid. The middle term “structures” is never distributed. The timber structures could all be houses.
**Q2.** No reptiles are mammals. All snakes are reptiles. So no snakes are mammals. Valid?
**A2.** Valid. Snakes sit wholly inside reptiles, which sit wholly outside mammals.
**Q3.** All good engineers check their figures. Amara checks her figures. So Amara is a good engineer. Valid?
**A3.** Invalid (undistributed middle). Careless engineers may also check figures.
**Q4.** All A are B. All A are C. So some B are C. When is this valid?
**A4.** Only if at least one A exists. Modern logic does not assume that, so it rejects the form; traditional logic accepts it.

### Key points
- Two premises, three terms; the middle term links the other two
- Valid means the form guarantees it; sound means valid and true
- Test with distribution rules or a Venn diagram
- Watch for the premise nobody said aloud

### Flashcards
- What is the middle term? :: The term in both premises but not in the conclusion.
- Valid vs sound? :: Valid: conclusion follows from form. Sound: valid with true premises.
- What is an enthymeme? :: An argument with a premise left unstated.
- Name the fallacy: all A are M, all B are M, so all A are B. :: Undistributed middle.

### Further study
- Book: Patrick Hurley, *A Concise Introduction to Logic* (chapters on categorical syllogisms).
- Book: Peter Smith, *An Introduction to Formal Logic* (free on the author’s site, logicmatters.net).
- Read: Stanford Encyclopedia of Philosophy, “Aristotle’s Logic”.

## Formal vs Informal Fallacy
> One kind of bad argument is broken in its skeleton; the other in its flesh.

### The idea
A **fallacy** is a pattern of reasoning that looks convincing but does not support its conclusion. A **formal fallacy** is wrong because of its structure: you can replace every noun with a letter and the error is still there. An **informal fallacy** may have a tidy structure but fails in its content: a word shifts meaning, a premise smuggles in the conclusion, or something irrelevant is offered as support.

The two main formal errors with “if” sentences are twins of two valid moves. **Modus ponens** (if P then Q; P; so Q) is valid. **Modus tollens** (if P then Q; not Q; so not P) is valid. **Affirming the consequent** (if P then Q; Q; so P) and **denying the antecedent** (if P then Q; not P; so not Q) are not. “If it rained, the road is wet. The road is wet. So it rained.” A water truck would do the same job.

### The informal family
**Relevance errors:** *ad hominem* (attack the person), appeal to popularity, appeal to an unqualified authority, red herring. **Weak support:** hasty generalisation from a few cases, **post hoc** (it came after, so it was caused by), false cause. **Built-in assumptions:** false dilemma (only two options offered), **begging the question** (the conclusion hides inside a premise), loaded question. **Language:** equivocation and amphiboly, which have their own chapters.

Note two subtleties. A circular argument is technically **valid**, since a conclusion does follow from itself; it is useless, not formally broken. And many informal “fallacies” are sometimes fine. Trusting a qualified structural engineer about a crack is reasonable; trusting a singer about it is not. A slippery-slope argument is acceptable if each step is actually supported.

### Examples
1. **Formal.** “If the server is down, the payment fails. The payment failed. So the server is down.” The card could be empty or the network slow. This is how hours of debugging get wasted.
2. **Informal, false dilemma.** “Either you buy this now or you do not care about your family.” Many other options exist.
3. **Informal, post hoc.** “We repainted the shop and sales rose, so the paint did it.” December may have done it.

### Where people go wrong
Shouting the Latin name and stopping. Naming a fallacy does not show the conclusion is false (that mistake is itself the **fallacy fallacy**). Say what is missing, and ask for it.

### Problems
**Q1.** “If he is a doctor, he studied for years. He is not a doctor. So he did not study for years.” Name the error.
**A1.** Denying the antecedent. Lawyers and engineers study for years too.
**Q2.** “Everyone is buying this phone, so it is the best.” Formal or informal?
**A2.** Informal: appeal to popularity.
**Q3.** “The report is reliable because it says it is accurate, and reliable reports are accurate.” What is wrong?
**A3.** Begging the question: the report’s own claim is the evidence.
**Q4.** Show with letters why affirming the consequent fails.
**A4.** Take P false and Q true. Then “if P then Q” is true and Q is true, yet P is false. One counterexample kills the form.

### Key points
- Formal errors survive when words are replaced by letters
- Informal errors depend on meaning, relevance or evidence
- Valid: modus ponens and modus tollens
- A fallacy shows poor support, not a false conclusion

### Flashcards
- Affirming the consequent? :: If P then Q; Q; therefore P. Invalid.
- Modus tollens? :: If P then Q; not Q; therefore not P. Valid.
- Is circular reasoning valid? :: Technically yes, but it proves nothing new.
- What is the fallacy fallacy? :: Concluding something is false only because one argument for it was bad.

### Further study
- Book: Douglas Walton, *Informal Logic: A Pragmatic Approach*.
- Book: T. Edward Damer, *Attacking Faulty Reasoning*.
- Read: Stanford Encyclopedia of Philosophy, “Fallacies”.

## Equivocation
> A word quietly changes its meaning halfway through an argument.

### The idea
**Equivocation** happens when a term is used in one sense in one premise and another sense elsewhere, while the argument depends on it being the same thing. It looks like a syllogism with three terms but really has four, which is why the old name in formal logic is the **fallacy of four terms**.

It works because most ordinary words have several meanings, and we switch between them without noticing. “Law” may be a rule of parliament or a regularity of nature. “Theory” may be a guess or a well-tested explanation. “Free” may mean costs nothing or unrestricted. The trick can be deliberate, as in advertising and politics, or an honest muddle inside your own head, which is worse because nobody catches it.

### How to catch it
Find the word that carries the argument. Write, for each place it appears, a plain substitute that says exactly what it means there. Then reread. If the substitutes differ, the bridge is broken. If you force the same meaning everywhere, one premise usually becomes obviously false.

### Examples
1. **The sandwich.** Nothing is better than eternal happiness. A sandwich is better than nothing. So a sandwich is better than eternal happiness. “Nothing” first means “there is no thing that”, then means “having nothing”.
2. **“Just a theory.”** “Evolution is only a theory, and theories are unproven guesses.” In science a theory is a broad explanation that has survived heavy testing, like germ theory.
3. **“Secure.”** A seller says the app is secure because it uses encryption. The buyer hears “my money cannot be stolen”. Encryption protects data in transit; it does not stop a weak password or a double charge.

### Where people go wrong
Calling every ambiguous word equivocation. Ambiguity alone is harmless. It becomes equivocation only when the argument **relies** on sliding between meanings.

### Problems
**Q1.** “Feathers are light. What is light cannot be dark. So feathers cannot be dark.” Which word slides?
**A1.** “Light”: low weight, then pale colour.
**Q2.** “You have a right to do this, so it is right to do it.” Explain.
**A2.** A “right” is an entitlement; “right” is morally good. You may be entitled to do something unkind.
**Q3.** A contract says work is “complete” when delivered. The client thinks it means installed and working. Is this equivocation?
**A3.** It becomes so if either side argues from one meaning to a conclusion using the other. The cure is a written definition.
**Q4.** Write your own example using “value”.
**A4.** For instance: “This stock has value (a price). Valuable things should be kept (worth to me). So keep the stock.”

### Key points
- One word, two meanings, one argument
- Replace the word with its exact sense each time
- Effective because switching feels natural
- Define key terms before arguing

### Flashcards
- Equivocation in one line? :: An argument that depends on a word changing meaning.
- Older formal name? :: Fallacy of four terms.
- Best test? :: Substitute the precise meaning at each use and reread.
- Ambiguity vs equivocation? :: Ambiguity is a property of words; equivocation is an argument exploiting it.

### Further study
- Book: S. Morris Engel, *With Good Reason: An Introduction to Informal Fallacies*.
- Read: Stanford Encyclopedia of Philosophy, “Fallacies” and “Ambiguity”.

## Amphiboly
> The words are clear; the way they are put together is not.

### The idea
**Amphiboly** is ambiguity that comes from grammar, not from any single word. “The engineer inspected the beam with the crack.” Which had the crack, the beam or a damaged instrument? Each word has one meaning. The structure allows two.

The usual culprits are **dangling or misplaced phrases**, **unclear pronouns** (“Juma told Ali he was late”), **scope** of an adjective (“old men and women”), lists with missing punctuation, and **negation** (“All the boxes are not damaged” may mean none are, or not all are). Comedy lives on it; contracts, building specifications and software requirements can die of it.

As a fallacy, amphiboly happens when someone takes the reading that was not meant and draws a conclusion from it. Ancient oracles used the technique: a prediction that fits either outcome can never be wrong.

### Why it matters in real work
In 2017 a United States appeals court considered a Maine overtime law whose list of exempt activities ended with “packing for shipment or distribution”, with no comma before “or”. Was distribution a separate exempt activity, or only part of “packing for”? The court read the law in favour of the delivery drivers, and the company, Oakhurst Dairy, later settled for about 5 million dollars. A comma would have prevented it.

### Examples
1. **Signs.** “Slow children crossing.” A request to drivers, or a remark about the children.
2. **Specification.** “Supply hardwood doors and windows.” Are the windows hardwood too? A quotation may price aluminium.
3. **Instruction to a team or an AI.** “Delete the users who signed up last week and have not paid.” Does “last week” also apply to “have not paid”? A wrong reading destroys data.

### Where people go wrong
Assuming your meaning is obvious because you know it. The writer is the person least able to see the second reading.

### Problems
**Q1.** Rewrite “Visiting relatives can be tiring” both ways.
**A1.** “It can be tiring to visit relatives.” “Relatives who visit can be tiring.”
**Q2.** “I saw the man on the hill with a telescope.” Give two readings.
**A2.** I used a telescope to see him; or the man (or even the hill) had the telescope.
**Q3.** Fix: “The foreman told the mason that his work was poor.”
**A3.** “The foreman said, ‘Your work is poor,’ to the mason”, or “The foreman admitted to the mason that his own work was poor.”
**Q4.** Fix: “All payments are not refundable.”
**A4.** “No payment is refundable” or “Not every payment is refundable”, whichever you mean.

### Key points
- Ambiguity from sentence structure, not word meaning
- Check pronouns, lists, modifiers and “not”
- In specifications, number items and repeat nouns
- Ask a stranger to restate the sentence

### Flashcards
- Amphiboly vs equivocation? :: Amphiboly: ambiguous grammar. Equivocation: ambiguous word.
- One cheap fix? :: Repeat the noun instead of using a pronoun.
- What did the Oakhurst case turn on? :: A missing comma in a list.
- Who finds your amphiboly best? :: Someone who does not know what you meant.

### Further study
- Read: Court of Appeals for the First Circuit, *O’Connor v. Oakhurst Dairy* (2017).
- Book: Benjamin Dreyer, *Dreyer’s English* (clear sentences).
- Book: Ann Seidman and others, or any legal drafting guide, on writing clauses with one meaning.

## Sorites Paradox
> One grain is not a heap. Adding one grain never makes a heap. So there are no heaps.
<!-- visual: sorites -->

### The idea
“Sorites” comes from the Greek for heap; the puzzle is credited to Eubulides of Miletus (4th century BCE). Start with two claims that each sound true: (1) one grain of sand is not a heap; (2) if a pile of n grains is not a heap, adding one grain will not make it one. Apply the second claim a million times and you must conclude that a million grains is not a heap. Every step is valid, the start is true, and the end is absurd.

So something has to give. The trouble is **vagueness**: words like heap, tall, bald, adult, rich and alive have clear cases, clear non-cases and a blurry band between with no obvious border.

### The main escapes
**Epistemicism** (Timothy Williamson): there is an exact grain at which a heap begins, but we cannot know it. The second premise is simply false somewhere. **Supervaluationism** (associated with Kit Fine): a sentence is true if it is true under every reasonable way of sharpening the word; “there is a sharp border” comes out true although no particular number is the border. **Degrees of truth** and **fuzzy logic** (building on Lotfi Zadeh’s fuzzy sets, 1965): “this is a heap” can be 0.3 true; each step passes on slightly less truth, so the small losses add up. **Contextualism:** the boundary moves as our attention moves.

Each pays a price: unknowable borders sound strange, degrees of truth simply raise a new vague line (when is it 100%?), and so on. There is no agreed winner.

### Examples
1. **Adulthood.** Nothing changes biologically at midnight on an 18th birthday. The law draws a sharp line anyway, because decisions need one.
2. **Engineering limits.** A code allows a crack up to a stated width. A crack a hair wider is not suddenly dangerous; the line is a managed choice with a safety margin built in.
3. **One more.** “One more late night will not hurt.” True each time, and ruinous in total. This is the sorites as a habit.

### Where people go wrong
Concluding the word is meaningless. Blurry edges do not erase clear cases: a lorry load is a heap and one grain is not.

### Problems
**Q1.** Write the sorites for “bald”.
**A1.** A man with 100,000 hairs is not bald; removing one hair never makes someone bald; so a man with no hairs is not bald.
**Q2.** In fuzzy logic a 1.70 m person is “tall” to degree 0.4 and “heavy” to degree 0.7. Using the minimum rule, how true is “tall and heavy”?
**A2.** 0.4.
**Q3.** If each of 10,000 premises is 0.9999 true, why can the conclusion still be false?
**A3.** Small shortfalls accumulate along the chain; high truth per step does not guarantee it at the end.
**Q4.** Give a case where a sharp arbitrary line is better than judgment, and a case where it is worse.
**A4.** Better: speed limits (predictable, enforceable). Worse: a scholarship lost by one mark with no review.

### Key points
- True premises, valid steps, absurd result
- Caused by vague predicates with borderline cases
- Escapes: hidden sharp line, supervaluation, degrees, context
- Practical life draws lines on purpose

### Flashcards
- What does “sorites” mean? :: Heap.
- Epistemicism? :: There is a sharp boundary but we cannot know where.
- Fuzzy logic’s move? :: Truth comes in degrees between 0 and 1.
- Practical lesson? :: Choose thresholds deliberately and keep a margin.

### Further study
- Book: Timothy Williamson, *Vagueness* (1994).
- Paper: Kit Fine, “Vagueness, truth and logic”, *Synthese* (1975).
- Read: Stanford Encyclopedia of Philosophy, “Sorites Paradox”.

## Gödel’s Incompleteness Theorems
> Any consistent rulebook rich enough for arithmetic leaves some arithmetic questions it cannot settle.
<!-- visual: godel -->

### The idea
Around 1900 David Hilbert hoped mathematics could be placed on a secure footing: one set of axioms, mechanical rules, every true statement provable, and a safe proof that no contradiction could ever arise. In 1931 Kurt Gödel, aged 25, showed this cannot be done.

**First theorem.** Take any formal system whose axioms can be listed by a computer program, that is strong enough to do basic arithmetic, and that is consistent. There is a sentence in its language that the system can neither prove nor disprove. (Gödel needed a slightly stronger assumption than consistency; J. Barkley Rosser removed it in 1936.)

**Second theorem.** Such a system cannot prove its own consistency. A stronger system may prove it, but then that one has the same problem.

### How the proof works
Step 1, **Gödel numbering**: give every symbol a code, so every formula and every proof becomes a number. Statements about proofs turn into statements about numbers, and arithmetic can talk about itself. Step 2: express “x is the code of a proof of formula y” inside arithmetic. Step 3, **diagonalisation**: build a sentence G that says, in effect, “G is not provable in this system”. If the system proved G, it would prove something false about its own proofs. If it is consistent, it therefore does not prove G, which is exactly what G says. So G is true of the natural numbers, yet unprovable there.

You could add G as a new axiom. The enlarged system then has a new Gödel sentence of its own. The gap moves; it never closes.

### Examples
1. **Goodstein’s theorem.** A statement about certain number sequences that always eventually reach zero. It is true, but cannot be proved in standard Peano arithmetic (Kirby and Paris, 1982); it needs stronger tools.
2. **The continuum hypothesis.** Gödel (1938) and Paul Cohen (1963) showed the standard axioms of set theory can neither disprove nor prove it.
3. **The halting problem.** Alan Turing (1936) showed no program can decide, for every program and input, whether it will stop. It is a close cousin of the same self-reference.

### Where people go wrong
It does not say “nothing can be proved” or “truth is relative”. It does not apply to every system: arithmetic with addition only (Presburger arithmetic) is complete and decidable. And the claim that it proves human minds beat computers (argued by J. R. Lucas and Roger Penrose) is strongly disputed.

### Problems
**Q1.** Code: 0 is 1, s (successor) is 2, = is 3. Encode “0=0” as 2<sup>a</sup> × 3<sup>b</sup> × 5<sup>c</sup>.
**A1.** 2<sup>1</sup> × 3<sup>3</sup> × 5<sup>1</sup> = 270.
**Q2.** Encode “s0=s0” (use primes 2, 3, 5, 7, 11).
**A2.** 2<sup>2</sup> × 3<sup>1</sup> × 5<sup>3</sup> × 7<sup>2</sup> × 11<sup>1</sup> = 808,500.
**Q3.** Why can any Gödel number be decoded in only one way?
**A3.** Every whole number above 1 factorises into primes in exactly one way.
**Q4.** “The system is inconsistent, so G might be provable.” Why does inconsistency escape the theorem?
**A4.** An inconsistent system proves everything, so it is complete and useless.

### Key points
- 1931: consistent arithmetic systems are incomplete
- They cannot prove their own consistency
- Method: numbers that encode statements, then self-reference
- Limits formal systems; it is not a licence for “anything goes”

### Flashcards
- First incompleteness theorem? :: A consistent, computably axiomatised system with basic arithmetic has undecidable sentences.
- Second theorem? :: It cannot prove its own consistency.
- What is Gödel numbering? :: Coding symbols, formulas and proofs as numbers.
- A complete, decidable arithmetic? :: Presburger arithmetic (addition only).

### Further study
- Book: Ernest Nagel and James Newman, *Gödel’s Proof*. Short and the best first read.
- Book: Douglas Hofstadter, *Gödel, Escher, Bach*.
- Book: Torkel Franzén, *Gödel’s Theorem: An Incomplete Guide to Its Use and Abuse*.
- Paper: Gödel (1931), “On formally undecidable propositions of *Principia Mathematica* and related systems”.
