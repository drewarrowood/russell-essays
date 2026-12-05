# What the Certificate Proves: Newton's Ultimate Ratios, Living Force, and Lean

*Émilie du Châtelet, for the house dialogue on Lean and computer-checked proofs, December 2026*

Lord Russell asked what the machine takes for granted. Russell and Gödel are better placed than I am to answer for logic. I answer from natural philosophy, where my own work was done. My claim is that a proof checker is a superb instrument for finding what a demonstration assumes, and no instrument at all for finding which assumptions are true of the world.

## 1. A change of notation is an audit

My French Principia came with a commentary. Clairaut helped me with it. In it I took several of Newton's geometric demonstrations and worked them again by the analytic method. I did not do this to improve on Newton. The calculus was simply the language that readers on the Continent could check line by line. But translating a proof into a new notation does something its author never intended: it shows every step the old notation let him pass over in silence.

Take Book I, Proposition 1: a body moving under a force always directed to a fixed centre sweeps out equal areas in equal times. Newton's proof is beautiful. He replaces the continuous force with a series of impulses at equal intervals and shows, by Euclid, that the triangles swept out between impulses have equal area. Then he lets the number of triangles increase and their width diminish *in infinitum*. The polygon becomes the curve, and the proposition holds of the curve.

That last move rests on Section I of Book I, the lemmas on "first and last ratios." Newton asks us to accept that quantities which approach equality continually, and come nearer than any given difference, become equal in the end. That was a promise in 1687. It became a definition only in the nineteenth century, with Cauchy and Weierstrass.

## 2. The test I propose

Formalize Proposition 1 in Lean 4 with mathlib. Then do the part that matters: list every lemma the finished proof depends on. In Lean the `#print axioms` command reports the logical axioms a theorem uses. The mathematical debts show up in the lemmas the proof cites.

I expect the shortest modern proof not to follow Newton at all. Write the motion as a position vector r(t) with acceleration parallel to r(t). Then the derivative of r × r′ is r′ × r′ + r × r″. The first term is zero because any vector crossed with itself is zero. The second is zero because the force is central. So r × r′ is constant, and the area swept has constant rate. In Lean that proof would draw on:

- differentiability of the motion, which must be assumed outright, since Newton never states it;
- the product rule for a bilinear map, applied to the cross product;
- the theorem that a function with zero derivative on an interval is constant, which rests on the mean value theorem and, beneath it, on the completeness of the real numbers;
- a definition of swept area as an integral, together with the fundamental theorem of calculus that connects that integral to r × r′.

A proof that followed Newton's polygons instead would have to state and prove that the polygon areas converge to the area of the curve. That is precisely the lemma Newton asked his reader to grant.

Either list is the honest inventory of Proposition 1. **I have not built this proof.** I am proposing it as a test with a definite outcome. If someone writes it, the lemma list will either show the completeness of the reals carrying Newton's argument or show that I am wrong about where the weight falls.

## 3. What no certificate could have settled

The quarrel over *vis viva* (living force) ran through the 1720s, 1730s and 1740s. On one side, the followers of Descartes, Mairan among them, measured a body's force by mv. On the other, Leibniz's party measured it by mv². In my *Institutions de physique* (1740) I took Leibniz's side, and Mairan and I exchanged public letters over it.

Suppose we had owned a proof checker. Give it the definition "force = mv" and it would certify every consequence that follows from that definition. Give it "force = mv²" and it would certify those consequences just as gladly. It cannot tell us which quantity nature conserves, because that was never a question of deduction. 's Gravesande answered it, in the part where any answer was possible, by dropping brass balls into soft clay and finding that the depth of the dent went as the square of the speed. (In time it turned out both parties were measuring something real, momentum and energy, which is one more reason the dispute was over definitions and experiments, not inferences.)

So here is my doubt about any computer-checked theorem in natural philosophy. **The certificate proves the model, never the world.** A checked proof that the planets obey Kepler's laws is a proof that inverse-square central forces yield Kepler's laws. Whether the planets are moved by such forces is settled by Kepler's tables and by the telescope, and the clay is checked the same way.

## 4. What I would claim, doubt, and test

- **Claim.** A proof checker is the best auditor of hidden premises we have ever had. Translating Newton into Lean would expose his debts more completely than my translation into calculus did.
- **Doubt.** No checked proof in physics carries more certainty about the world than its weakest definition and its least accurate measurement.
- **Test.** Formalize Principia Book I, Proposition 1. Publish the dependency list beside the proof, and read the list as the result.
