"""Exact S4 outcome probabilities in the original four-spin complementary channel."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import permutations, product
import json

CHARACTERS = {
    '4': (1,1,1,1,1), '31': (3,1,-1,0,-1), '22': (2,0,2,-1,0),
    '211': (3,-1,-1,0,1), '1111': (1,-1,1,1,-1)
}
CLASSES = [(1,1,1,1),(1,1,2),(2,2),(1,3),(4,)]


def cycle_type(p):
    visited=set()
    lengths=[]
    for i in range(len(p)):
        if i in visited:
            continue
        j=i
        length=0
        while j not in visited:
            visited.add(j)
            length+=1
            j=p[j]
        lengths.append(length)
    return tuple(sorted(lengths))


def pauli_action(ket,word):
    shift=mask=0
    powers_i=0
    for j,z in enumerate(word):
        shift |= int(z in (1,2))<<(3-j)
        mask |= int(z in (2,3))<<(3-j)
        powers_i += int(z==2)
    phase=((1,0),(0,1),(-1,0),(0,-1))[powers_i%4]
    out=[(0,0)]*16
    for j,value in ket.items():
        sign=(-1)**(bin(j&mask).count('1'))
        out[j^shift]=(value*sign*phase[0],value*sign*phase[1])
    return out


def measure(ket):
    vectors={e:pauli_action(ket,e) for e in product(range(4),repeat=4)}
    norm=sum(i*i for i in ket.values())
    by_class=defaultdict(int)
    for p in permutations(range(4)):
        value=imag=0
        for e,v in vectors.items():
            u=vectors[tuple(e[j] for j in p)]
            w=27**e.count(0)
            for (x,y),(z,t) in zip(u,v):
                value+=w*(x*z+y*t)
                imag+=w*(x*t-y*z)
        assert imag==0
        by_class[cycle_type(p)] += value
    masses={name:F(row[0]*sum(h*by_class[c] for h,c in zip(row,CLASSES)),24*norm*30**4)
            for name,row in CHARACTERS.items()}
    assert min(masses.values()) >= 0 and sum(masses.values())==1
    return masses


if __name__=='__main__':
    dimer={5:1,6:-1,9:-1,10:1}
    triplets={3:2,12:2,5:-1,6:-1,9:-1,10:-1}
    a=measure(dimer)
    b=measure(triplets)
    assert a==b
    print(json.dumps({'p':'1/10','checks':['dimer','coupled triplets'],
                      'environment_S4_sector_mass':{k:str(v) for k,v in a.items()}},indent=2))
