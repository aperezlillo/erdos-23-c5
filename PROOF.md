# A sharp bipartization bound for one-vertex extensions of pentagon-colourable graphs

Research draft by aperezlillo, 27 December 2026. Computer-assisted partial result for [Erdős #23](https://erdosproblemaday.com/problem/23). External review and priority check pending.

## Statement

Let D(G) be the minimum number of monochromatic edges over all two-colourings, equivalently the fewest edges whose removal makes G bipartite. Consider finite simple triangle-free graphs G on N = 5m + r vertices, m ≥ 1 and 0 ≤ r ≤ 4, such that G − z has a homomorphism to the five-cycle for some vertex z. Write h = 1 if r ≥ 3 and h = 0 otherwise. Our candidate theorem is

**max D(G) = m² + hm + [r = 2 and m ≥ 2]** over this class.

Here brackets denote an indicator. In particular any counterexample at order 5m must remain non-homomorphic to the pentagon after every single vertex deletion. The argument imposes no minimum degree condition. It gives no upper bound for graphs outside the stated class.

## Sharpness

For a complete pentagon blow-up the optimum is the smallest product of adjacent class sizes. Indeed any fixed colouring can be made constant in each class in turn without increasing the cost, since that class is independent and its vertices have identical neighbours. At least one pair of consecutive classes then agrees in colour and any one pair can be the sole agreement.

Start with five classes of size m. Add one vertex in class 0 for r = 1, one each in classes 0, 2, 4 for r = 3, and one each in all classes except 1 for r = 4. These examples attain the claimed values. For N = 7 the pentagon with two isolated vertices suffices.

For r = 2 and m ≥ 2 use [Juan Beltran's construction](https://erdosproblemaday.com/submission/jbpjxs), credited there on 27 December 2026. Here is a short argument for its lower bound. In the balanced blow-up select one vertex from each of classes 1 and 4. Add adjacent x and y, joining x to both selected vertices and y to all other vertices of those two classes. This is triangle-free, and after deleting x we can put y in class 0.

The original blow-up costs at least m². To pay exactly m² overall all added edges must be bichromatic, so classes 1 and 4 both contain both colours. Pick one vertex independently and uniformly in each original class. The expected number of monochromatic edges on the resulting pentagon is the original cost divided by m². Every choice has at least one such edge. With positive probability both chosen vertices in classes 1 and 4 match the colour chosen in class 0, giving at least two. The expectation thus exceeds one, a contradiction. This proves the required lower bound without relying on a search.

## Completion and cuts

Fix a homomorphism of G − z to the pentagon. Let the five class sizes be n_i and let s_i count neighbours of z in class i, indexed cyclically from 0. Between consecutive classes insert every missing edge except between two neighbours of z. Such pairs were already nonedges by triangle-freeness. The completion is triangle-free and D cannot decrease on adding edges. Empty classes are allowed. Equivalently the templates are blow-ups of the Mycielski graph of the pentagon with the apex kept singleton and other weights allowed to vanish.

Rotate the order and write the sizes as (A,B,C,D,E) and neighbour counts as (u,v,w,x,y), where x now denotes a count. Start with colours 0,0,1,0,1. Optionally flip the neighbours of z in A and/or B. Each row gives the cost away from z and the two possible extra costs at z.

| Flipped groups | Away from z | z coloured 1 | z coloured 0 |
| --- | --- | --- | --- |
| Neither | AB − uv | w+y | x+u+v |
| A only | AB + u(E−B−y) | w+y+u | x+v |
| B only | AB + v(C−A−w) | w+y+v | x+u |
| Both | AB + u(E−B−y) + v(C−A−w) + uv | w+y+u+v | x |

For example the first flip loses u(B−v) old agreements and gains u(E−y). The two flipped groups have no edges between them, so the changes add. We need only one of these 40 cuts to meet the bound. No claim about finding an optimal cut for each template is needed.

## Finite reduction

First target T = m² + hm + [r = 2], treating order seven separately. Let the least adjacent size sum be 2m+h−k. Averaging the five sums shows k ≥ 0, since floor(2(r−1)/5) ≤ h. Put a_i = n_i−m.

**Large deficit.** If k ≥ 3, take a pair with minimum sum and no flips. Its cost is at most the product of those two sizes plus floor((N−1)/2), by choosing the better colour for z. For m ≥ 5 and h = 0 this is at most (m−2)(m−1) + (5m+1)/2 ≤ m². For h = 1 it is at most (m−1)² + (5m+3)/2 ≤ m²+m. For m from 1 through 4 the program checks all such size tuples up to rotation and reflection by finite subdivision below.

**Profiles.** For k = 0,1,2 define d = h−k and b_i = a_i+a_{i+1}−d. These five nonnegative integers have minimum zero and sum 2(r−1)−5d. Enumerate all compositions of this total by four separators, retaining one representative per rotation and reflection. A negative total gives no profiles. The unique solution is

    2 a_i = d + b_i − b_{i+1} + b_{i+2} − b_{i+3} + b_{i+4}.

The numerator is even by the sum constraint. Reflections and rotations of edge sums correspond to reflections and rotations of the vertex classes. The verifier checks the reconstructed sums. There are 5, 90 and 495 profiles respectively over all residues.

**Zero deficit.** Use only rotations with a_0+a_1 = h. In the table replacing sizes by offsets a_i subtracts exactly m²+hm from every cost, since the differences of sizes are unchanged. We can now enlarge the domain to all nonnegative neighbour counts. For each coordinate take one of 0,1,2,3,4 or 5+t with arbitrary integer t ≥ 0. Over each such cell seek one or two residual costs whose sum has the following properties.

1. Its value at all t = 0 is strictly below the number of chosen costs times (1+[r = 2]).
2. Every linear coefficient in the t variables is nonpositive, as measured by incrementing one coordinate by one at the origin.
3. All mixed coefficients are nonpositive. This is automatic from the table after excluding the both-flipped row when u and v both vary.

There are no square terms. Thus the average stays strictly below the next integer and at least one integer residual is at most [r = 2] everywhere, possibly a different one at different points. The verifier finds a single witness in 38,864 cells and a pair in the remaining 16.

**Finite subdivision.** For k = 1,2 and m < 16 use all feasible m, starting at max(1,−min a_i). Also use this procedure for the small large-deficit cases above and separately for every size tuple of sum six at N = 7 with target one. Start from the product of integer intervals [0,n_i]. For each rotation the unflipped first cost is bounded above by using lower endpoints for u,v and upper endpoints for w,y. For the other cost take the upper endpoint for x and maximize u+v−uv at the four corners, valid by separate affinity. If neither bound works for any rotation, bisect a longest interval and check both halves. At a singleton try all 40 cuts before reporting failure.

**Infinite tail.** For k = 1,2 take m = M+2t with M in {16,17} and integer t ≥ 0. Each n_i ≥ m−7 because a_i ≤ r−1−2d by the two disjoint remaining pairs and a_i ≥ d−max a_j. For r ≥ 3 use d ≥ −1, otherwise d ≥ −2. The following intervals are inclusive and their endpoints are affine in t.

- Start with [0,1], [2,floor(m/2)], [floor(m/2)+1,n_i].
- If a box fails the first check, split the first interval into singletons. Split the second at 2, 3 and [4,floor(m/2)]. Cover the last by [floor(m/2)+1,m−4], [m−3,m−1], and the singletons m through m+max(a_i,0). Overshooting n_i is harmless since the expressions are checked on a superset.

Use the same unflipped bounds, keeping the four corners as separate polynomials for a single chosen cut. For refined boxes made only of designated singletons the full table is available. For each upper bound minus T the resulting polynomial P has degree at most two. The three tests are

    P(0) ≤ 0
    P(1) − P(0) ≤ 0
    P(2) − 2P(1) + P(0) ≤ 0.

These are the coefficients in the basis 1, t, t(t−1)/2, proving P(t) ≤ 0 for all nonnegative integers. The check requires all corners for the same cut to pass. The run finds a covering cut on 284,231 coarse boxes and 13,300 refined boxes. All counts are across residues and parities.

## Audit

Run the commands in the [README](README.md). [verify.py](verify.py) generates the certificate from scratch and raises an exception on an uncovered case. [results.txt](results.txt) records totals. [test_verify.py](test_verify.py) checks direct edge counts for 500 seeded templates, independently enumerates size profiles at m = 3, checks all 43,472 ordered weight vectors of orders 5 through 9 and enumerates every cut up to colour reversal for Beltran's graphs at m = 1,2,3. Those tests are safeguards, separate from the proof. Neither floating-point calculations nor external solvers are used.

## Alternative replay and exact enumeration

The second certificate checker [replay.cpp](replay.cpp) reconstructs the edge list on the eleven cells and evaluates the cuts by summing products of cell weights. It generates offsets directly in the interval [−7,5] using their sum, the least adjacent sum and dihedral symmetry on the sizes. At zero deficit, it computes even the mixed coefficients by differencing at m = 12. The offset cancellation proved above makes the residual independent of this choice. It looks for either one nonpositive polynomial or a sum of two with constant at most one and all higher coefficients nonpositive. This integer argument is valid even when the witnessing cut varies with the point.

For the other deficits it checks every size profile for orders 5 to 24 and uses the large-deficit lemma thereafter. At deficits one and two, for m = 5 through 15 it adaptively subdivides the integer ranges. For m ≥ 16 it starts with the entire box, splitting only as needed along a grid with singleton counts 0 to 5, intervals [6,floor(m/2)] and [floor(m/2)+1,m−7], and singletons from m−6 up to the class size. Adjacent grid boundaries agree for all t by their slopes and intercepts. For every terminal box the same cut passes at all 32 corners, using the quadratic coefficient check above for the infinite tail. This suffices by separate affinity in the five counts at each fixed m. Orders 5 through 24 already include the exceptional order seven. The alternate replay shares the mathematical reduction with the Python proof.

As a distinct finite check, [exact.cpp](exact.cpp) computes the true optimum without restricting to the 40 cuts. Each cell consists of independent twins and can be assumed monochromatic. Fix the apex colour by symmetry. For each of 32 assignments to the five non-neighbour cells, the five neighbour cells can be optimized separately since they have no edges between them. Enumeration of the ten cell weights for 5 ≤ N ≤ 26 covers 183,579,110 ordered vectors, or 18,391,942 orbits after rotations and reflections. All 22 maxima agree with the statement. This last computation alone gives no conclusion beyond order 26.
