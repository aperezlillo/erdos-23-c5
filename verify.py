"""Finite integer certificate for the one-vertex C5 extension bound.

Python 3.10+ standard library only. Run without external inputs.
"""
from collections import Counter
from itertools import combinations, product


def rotations(a):
    for i in range(5):
        yield a[i:] + a[:i]


def profiles(r,k):
    # b_i is the excess of the i-th pair sum over the minimum d.
    d = r//3-k
    total = 2*(r-1)-5*d
    for cuts in combinations(range(total+4),4):
        b = tuple(y-x-1 for x,y in zip((-1,)+cuts,cuts+(total+4,)))
        if min(b) != 0 or b != min(*rotations(b), *rotations(b[::-1])):
            continue
        a = tuple((d+u-v+w-x+y)//2 for u,v,w,x,y in rotations(b))
        if sum(a) != r-1 or any(a[i-1]+a[i] != d+b[i-1] for i in range(5)):
            raise ArithmeticError((r,k,a,b))
        yield a


def cuts(a, s, tight=False):
    """Costs, or residual costs after removing m² + floor(r/3)m on tight pairs."""
    for (A,B,C,D,E), (u,v,w,x,y) in zip(rotations(a), rotations(s)):
        if tight and A+B != (sum(a)+1)//3:
            continue
        for base, left, right in (
            (A*B-u*v, w+y, x+u+v),
            (A*B+u*(E-B-y), w+y+u, x+v),
            (A*B+v*(C-A-w), w+y+v, x+u),
            (A*B+u*(E-B-y)+v*(C-A-w)+u*v, w+y+u+v, x),
        ):
            yield base+left
            yield base+right


def tight_witness(a, s):
    f = list(cuts(a,s,True))
    slopes = []
    for j,b in enumerate(s):
        if b == 5:
            g = cuts(a, s[:j]+(6,)+s[j+1:],True)
            slopes.append([y-x for x,y in zip(f,g)])
    positions = [i for i in range(5) if a[i]+a[(i+1)%5] == (sum(a)+1)//3]
    target = int(sum(a)==1)
    # The both-flipped cut has a positive uv term. Exclude it if both vary.
    eligible = []
    for i in range(len(f)):
        j = positions[i//8]
        if i%8 < 6 or min(s[j],s[(j+1)%5]) < 5:
            eligible.append(i)
    for length in (1,2):
        for group in combinations(eligible, length):
            if sum(f[i] for i in group) < (target+1)*length and all(
                sum(row[i] for i in group) <= 0 for row in slopes
            ):
                return group
    raise ArithmeticError((a,s))


def bounds(sizes, box):
    """Upper bound for ten unflipped cut costs over an integer box."""
    for (A,B,_,_,_), ((l,h),(r,g),w,x,y) in zip(rotations(sizes), rotations(box)):
        yield A*B-l*r+w[1]+y[1]
        # u+v-uv is bilinear. Keep each corner separate for symbolic checking.
        yield tuple(A*B+x[1]+u+v-u*v for u in (l,h) for v in (r,g))


def finite(sizes, threshold, box):
    for cost in bounds(sizes,box):
        if (max(cost) if isinstance(cost,tuple) else cost) <= threshold:
            return 1
    length,j = max((h-l,i) for i,(l,h) in enumerate(box))
    if not length:
        if min(cuts(sizes,tuple(l for l,h in box)))<=threshold:
            return 1
        raise ArithmeticError((sizes,box))
    l,h = box[j]
    mid = (l+h)//2
    return sum(finite(sizes,threshold,box[:j]+(part,)+box[j+1:])
               for part in ((l,mid),(mid+1,h)))


def holds(x,y,z):
    # Values of a quadratic at t=0,1,2 in the binomial basis.
    return x <= 0 and y-x <= 0 and z-2*y+x <= 0


def symbolic(a, start, indices, refined):
    r = sum(a)+1
    rows = []
    for m in (start, start+2, start+4):
        sizes = tuple(m+i for i in a)
        box = []
        for n,i in zip(sizes, indices):
            intervals = ([(0,1),(2,m//2),(m//2+1,n)] if not refined else
                         [(0,0),(1,1),(2,2),(3,3),(4,m//2),
                          (m//2+1,m-4),(m-3,m-1),*((m+j,m+j) for j in range(max(n-m,0)+1))])
            box.append(intervals[i])
        if refined and all(i<4 or i>=7 for i in indices):
            rows.append(list(cuts(sizes, tuple(l for l,h in box))))
        else:
            rows.append(list(bounds(sizes,tuple(box))))
    for costs in zip(*rows):
        corners = zip(*costs) if isinstance(costs[0],tuple) else [costs]
        if all(holds(*(v-goal(start+2*i,r) for i,v in enumerate(c))) for c in corners):
            return True
    return False


def goal(m,r):
    return m*m+(r//3)*m+int(r==2)


def verify(r):
    stats = Counter()
    for a in profiles(r,0):
        stats['profiles k=0'] += 1
        for s in product(range(6),repeat=5):
            stats[f'tight witnesses of size {len(tight_witness(a,s))}'] += 1
    for k in (1,2):
        for a in profiles(r,k):
            stats[f'profiles k={k}'] += 1
            for m in range(max(1,-min(a)),16):
                sizes = tuple(m+i for i in a)
                stats['finite boxes'] += finite(sizes,goal(m,r),tuple((0,n) for n in sizes))
            for start in (16,17):
                for indices in product(range(3),repeat=5):
                    if symbolic(a,start,indices,False):
                        stats['coarse boxes'] += 1
                        continue
                    parts = ((0,1),(2,3,4))
                    for sub in product(*(parts[i] if i<2 else range(5,8+max(z,0)) for i,z in zip(indices,a))):
                        if not symbolic(a,start,sub,True):
                            raise ArithmeticError((a,start,sub))
                        stats['refined boxes'] += 1
    # For larger m the short adjacent pair estimate handles k>=3.
    for m in range(1,5):
        for prefix in product(range(5*m+r),repeat=4):
            sizes = prefix+(5*m+r-1-sum(prefix),)
            if sizes[-1]<0 or min(sizes[i-1]+sizes[i] for i in range(5))>2*m+r//3-3:
                continue
            if sizes == min(*rotations(sizes),*rotations(sizes[::-1])):
                stats['small boxes'] += finite(sizes,goal(m,r),tuple((0,n) for n in sizes))
    return dict(stats)


if __name__ == '__main__':
    # Sharpen the generic r=2 upper bound at m=1.
    for separators in combinations(range(10), 4):
        n = tuple(y-x-1 for x,y in zip((-1,)+separators, separators+(10,)))
        finite(n, 1, tuple((0,v) for v in n))
    print("order 7 checked separately, bound 1")
    for r in range(5):
        print(r,verify(r),flush=True)
