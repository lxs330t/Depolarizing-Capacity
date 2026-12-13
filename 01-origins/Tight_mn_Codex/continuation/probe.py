"""Same-cut experiments. Run from any directory with NumPy and the source package."""
import collections
import itertools
import json
import math
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verification"))
from check_local_gain import (I2, PAULIS, WORDS, PauliChannel, adj, binary_entropy,
                              clone_prefix_entropy, entropy, entropy_from_weights, refinements, swap_matrix)
from probe_root4 import double_block_score, examine


class CosetReadout:
    """Push forward the error-weight profile by exact discrete convolution.

    Then rebuild normalized Gram blocks with Pauli phases. No folded moment
    approximation or independent logical sites enter this calculation.
    """
    def __init__(self, channel, generators):
        self.channel = channel
        labels = [0]
        for h in generators:
            assert h not in labels
            labels += [x ^ h for x in labels]
        self.labels = np.array(labels)
        self.ops = channel.isometries[self.labels]
        p = channel.p
        prob = [1-p, p/3, p/3, p/3]
        profiles = {(0,)*(len(labels)-1): 1.}
        for site in range(4):
            delta = [tuple(int((e ^ WORDS[h][site]) != 0) - int(e != 0)
                           for h in labels[1:]) for e in range(4)]
            updates = collections.defaultdict(float)
            for previous, mass in profiles.items():
                for e in range(4):
                    key = tuple(a+b for a,b in zip(previous,delta[e]))
                    updates[key] += mass*prob[e]
            profiles = updates
        self.profiles = []
        for key, mass in profiles.items():
            ratios = (p/(3*(1-p)))**np.array((0,)+key, dtype=float)
            self.profiles.append((mass, np.sqrt(ratios/ratios.sum())))
        assert abs(sum(w for w,_ in self.profiles)-1) < 1e-13
        self.cosets = []
        seen = set()
        for e in range(256):
            if e not in seen:
                coset = e ^ self.labels
                self.cosets.append(coset)
                seen.update(coset.tolist())
        self.flag_entropy = entropy_from_weights([channel.weights[c].sum() for c in self.cosets])

    def conditional_entropy(self, state):
        raw = self.ops.reshape(len(self.labels),-1)
        moment = (self.ops @ state).reshape(len(self.labels),-1) @ adj(raw)
        return sum(mass*entropy(d[:,None]*moment*d[None,:]) for mass,d in self.profiles)

    def direct_entropy(self, state):
        gram = self.channel.environment(state)
        out = 0.
        for c in self.cosets:
            mass = self.channel.weights[c].sum()
            out += mass*entropy(gram[np.ix_(c,c)] / mass)
        return out


def cut_states(w, measured, basis):
    s = w.shape[1]
    enc = w.reshape(2,2,s)
    if measured == 0:
        enc = enc.transpose(1,0,2)
    for i,x in enumerate(basis.T):
        f = np.einsum("j,ijs->is",x.conj(),enc)
        a = f @ adj(f)
        trace = np.trace(a).real
        if trace > 0:
            yield str(i), trace/s, a/trace


def readout_forest(c,w,basis,pure_axis=None):
    # ZZII direction, the full joint subgroup on the first two pairs of
    # neighboring sites, and the full original environment. All fixed in tree.
    hs = [kind*(4**(3-i)+4**(2-i)) for i in range(3) for kind in (1,3)]
    reductions = {"pair_ZZII":CosetReadout(c,[hs[1]]),
                  "pair_XYZI":CosetReadout(c,[64+2*16+3*4]),
                  "coset4":CosetReadout(c,hs[:2]),
                  "coset16":CosetReadout(c,hs[:4])}
    def metrics(state):
        u = c.entropies(state)
        y = {k:D.conditional_entropy(state) for k,D in reductions.items()}
        y["clone2"] = clone_prefix_entropy(c,state,2)
        y["clone3"] = clone_prefix_entropy(c,state,3)
        y["clone4"] = clone_prefix_entropy(c,state,4)
        y["full"] = u["e"]
        return u,y
    start = list(cut_states(w,1,basis))
    assert abs(sum(q for _,q,_ in start)-1)<1e-12
    ell,t = double_block_score(c,w)
    init = sum(q*c.entropies(s)["t"] for _,q,s in start)
    external = max(0.,c.entropies(I2/2)["t"])
    h = math.log2(w.shape[1])-sum(q*entropy(s) for _,q,s in start)
    total = collections.defaultdict(float)
    parents = start
    nodes = []
    history = {}
    for pair,sharp in ([((0,1),1)] if pure_axis is not None else [((0,1),.55),((1,2),.70)]):
        swap = adj(c.encoder)@swap_matrix(*pair)@c.encoder
        following = []
        for path,reach,state in parents:
            history[path] = state
            if pure_axis is not None:
                assert np.linalg.norm(state-I2/2)<1e-12
                observable = PAULIS[pure_axis]
                children = [(.5,(I2+observable)/2),(.5,(I2-observable)/2)]
            else:
                children = refinements(state,swap,sharp)
            u,y = metrics(state)
            measured = [(q,*metrics(s)) for q,s in children]
            ca,cb = [u[k]-sum(q*a[k] for q,a,_ in measured) for k in ("a","b")]
            credits = {k: ca-2*cb+2*(v-sum(q*z[k] for q,_,z in measured)) for k,v in y.items()}
            real = sum(q*a["t"] for q,a,_ in measured)-u["t"]
            assert abs(credits["full"]-real)<1e-10 and max(credits.values()) <= real+1e-10
            for k,g in credits.items():
                total[k] += reach*g
            nodes.append(dict(path=path,reach=reach,branch_probs=[q for q,_ in children],
                              chi_A=ca,chi_B=cb,credits=credits))
            following.extend((path+str(i),reach*q,s) for i,(q,s) in enumerate(children))
        parents = following
    leaves = [dict(path=path,reach=q,t=c.entropies(s)["t"]) for path,q,s in parents]
    assert abs(sum(b["reach"]*b["t"] for b in leaves)-init-total["full"])<1e-11
    endpoints = {}
    for name,D in reductions.items():
        # Each conditional entropy omits the same H(coset), which cancels.
        def offset(s):
            return D.conditional_entropy(s)-c.entropies(s)["e"]
        diff = 2*(sum(q*offset(s) for _,q,s in parents)-sum(q*offset(s) for _,q,s in start))
        assert abs(total["full"]-total[name]-diff)<5e-10
        assert abs(D.direct_entropy(start[0][2])-D.conditional_entropy(start[0][2]))<1e-10
        endpoints[name] = diff
    nested = None
    if pure_axis is None:
        root_part = reductions["coset16"]
        def chosen(path):
            return "coset16" if len(path) == 1 else ("coset4" if path[1] == "0" else "pair_ZZII")
        def coherence(part, s):
            return part.flag_entropy+part.conditional_entropy(s)-c.entropies(s)["e"]
        switch = 0.
        gain = 0.
        for v in nodes:
            name = chosen(v["path"])
            new_part = reductions[name]
            assert set(new_part.labels).issubset(set(root_part.labels))
            gain += v["reach"]*v["credits"][name]
            if len(v["path"]) == 2:
                s = history[v["path"]]
                switch += 2*v["reach"]*(coherence(root_part,s)-coherence(new_part,s))
        end = 2*sum(q*coherence(reductions[chosen(path[:-1])],s) for path,q,s in parents)
        end -= 2*sum(q*coherence(root_part,s) for _,q,s in start)
        loss = total["full"]-gain
        assert switch < 1e-10 and abs(loss-end-switch)<5e-10
        nested = dict(credit=gain,loss=loss,leaf_minus_start=end,switch=switch)
    return dict(p=c.p,rank=w.shape[1],measured_half=2,h_X=h,half_score=t/2,root_leakage=ell,
                start=init,external=external,m_X=t/2-init,total_gain=total,endpoint_losses=endpoints,
                residuals={k:max(0.,t/2-max(init,init+g,external)) for k,g in total.items()},
                nested=nested,nodes=nodes,leaves=leaves)


def repetition(p,b):
    u,v = 1-p,p/3
    a,d = u*u+3*v*v, 2*u*v+2*v*v
    c0 = (u**4+3*v**4)/a+3*(2*u*u*v*v+2*v**4)/d
    gamma = 4*(1-c0)/3
    nu = 2*math.sqrt(u*v)+2*v
    def majority_error():
        # Fixed physical ZZ measurement of each two-site clone.
        pr = [(1-nu**2)/2,(1+nu**2/3)/2]
        errors = []
        for k in range(b+1):
            pm = [math.comb(b,k)*x**k*(1-x)**(b-k) for x in pr]
            errors.append(min(pm))
        return sum(errors)/2
    def bounds(e):
        return {"error":e, "credit_lower":1-2*binary_entropy(e),
                "missing_credit_upper":2*binary_entropy(e)}
    # Direct check of the support-complement effect in the 16-dimensional
    # marginal environment. Phases come from actual physical Pauli errors.
    sing = np.array([0,1,-1,0])/math.sqrt(2)
    rho0 = np.outer(sing,sing)
    rho1 = (np.eye(4)-rho0)/3
    words = list(itertools.product(range(4),repeat=2))
    op = np.array([np.kron(PAULIS[i],PAULIS[j])*math.sqrt((v if i else u)*(v if j else u))
                   for i,j in words])
    def gram(r):
        return (op@r).reshape(16,-1)@adj(op.reshape(16,-1))
    eig,basis = np.linalg.eigh(gram(rho0))
    null = basis[:,eig<1e-12]
    effect = null@adj(null)
    assert abs(np.trace(effect@gram(rho0))) < 1e-12
    assert abs(np.trace(effect@gram(rho1)).real-gamma)<1e-12
    return {"p":p,"copies":b,"optimal_single_click":gamma,
            "pair_click":bounds((1-4*p*(1-p)/3)**b/2),
            "coset4_click":bounds((1-gamma)**b/2),"clone_ZZ":bounds(majority_error())}


def main():
    # YY repetition subspace, real orthonormal basis. The physical Z basis
    # cut on half 2 gives pi_2 for each nonzero outcome.
    w = np.array([[1,0],[0,1],[0,1],[-1,0]], dtype=complex)/math.sqrt(2)
    yy = readout_forest(PauliChannel(.1),w,I2,3)
    y_label = readout_forest(PauliChannel(.1),w,I2,2)
    right = double_block_score(PauliChannel(29/250),w)[1]
    assert abs(2*yy["half_score"]-.212530150319) < 1e-9
    assert abs(right-.002318592360) < 1e-9
    assert abs(y_label["total_gain"]["pair_ZZII"]-y_label["total_gain"]["clone2"]) < 1e-11
    rng = np.random.default_rng(5519)
    w,_ = np.linalg.qr(rng.normal(size=(4,2))+1j*rng.normal(size=(4,2)))
    enc = w.reshape(2,2,2)
    marginal = np.einsum("ijs,iks->jk",enc,enc.conj())/2
    candidate = readout_forest(PauliChannel(.13),w,np.linalg.eigh(marginal)[1])
    optimal = readout_forest(PauliChannel(.01),np.eye(4),I2)
    scan = []
    for p in (.01,.10,.20):
        c = PauliChannel(p)
        for rank in (1,2,3,4):
            best = None
            for seed in ([5519] if rank in (1,4) else [5519,5520,5521,5522]):
                rng = np.random.default_rng(seed)
                z,_ = np.linalg.qr(rng.normal(size=(4,rank))+1j*rng.normal(size=(4,rank)))
                if rank == 4:
                    z = np.eye(4)
                val = double_block_score(c,z)[1]
                if best is None or val>best[0]:
                    best = (val,seed,z)
            # Also include the explicitly specified correlated projection.
            if rank == 2:
                y = np.array([[1,0],[0,1],[0,1],[-1,0]],dtype=complex)/math.sqrt(2)
                val = double_block_score(c,y)[1]
                if val > best[0]:
                    best = (val,"YY",y)
            probe = examine(c,best[2])
            scan.append(dict(seed=best[1],**probe))
    print(json.dumps({"floating_point":True,"YY":yy,"YY_y_label":y_label,
                      "seed5519":candidate,"optimal_p01":optimal,
                      "repetition":[repetition(.01,256),repetition(.2,15)],"rank_probes":scan},
                     indent=2,allow_nan=False))


if __name__ == "__main__":
    main()
