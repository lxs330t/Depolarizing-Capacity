"""Evaluate the tilted binary experiments on the genuine t=1/8 two-singlet cut."""
import json
import math
from pathlib import Path
import numpy as np
from support_readout import logical, block_maps, physical_blocks

t=1/27


def marginal_blocks():
    v=logical()
    r=np.einsum('rab,rcb->ac',v,v.conj())
    vals,vecs=np.linalg.eigh(r)
    w=(vecs*np.sqrt(vals)).T
    for blocks in block_maps():
        d=blocks.shape[1]
        yield np.einsum('ra,sb,uijab->urisj',w,w.conj(),blocks,
                        optimize=True).reshape(16,2*d,2*d)


def experiments(blocks,n):
    pairs=[]
    for arr in blocks:
        m=arr.shape[-1]
        flags=arr.copy().reshape((2,)*n+(m,m))
        for i in range(n):
            choices=flags.reshape(1<<i,2,1<<(n-i-1),m,m).sum(axis=2)
            pairs.append(choices)
            at=np.moveaxis(flags,i,0)
            at[1]+=t*at[0]
            at[0]*=(1-t)
    # Prefixes are classical. Matrices from the same spin sector size can
    # be diagonalized in batches without joining distinct experiments.
    sizes=sorted(set(g.shape[-1] for g in pairs))
    return [np.concatenate([p for p in pairs if p.shape[-1]==m]) for m in sizes]


def risks(pairs,s):
    answer=0.
    for a in pairs:
        d=a[:,0]-s*a[:,1]
        eig=np.linalg.eigvalsh(d)
        answer+=(np.trace(a[:,0],axis1=1,axis2=2).real.sum()
                 -np.maximum(eig,0).sum())
    return answer


def primitive(s):
    return ((1-t)*math.log(s)-math.log1p(s)+t*math.log1p(t*s))/math.log(2)


def grid_bounds(pairs,k,reverse=False):
    def values(x):
        cost=gradient=0.
        for pair in pairs:
            a,b=pair[:,0],pair[:,1]
            if reverse:
                a,b=b,a
            if x==0:
                gradient+=np.trace(b,axis1=1,axis2=2).real.sum()
                continue
            eig,v=np.linalg.eigh(a-x*b)
            choose_zero=eig>0
            # On ties either physical decision is optimal.
            bv=b@v
            slope=np.einsum('zij,zij->zj',v.conj(),bv).real
            gradient+=np.sum(slope*choose_zero)
            cost+=np.trace(a,axis1=1,axis2=2).real.sum()-np.maximum(eig,0).sum()
        return cost,gradient
    den=math.log(2)
    if reverse:
        moment0=lambda x:(math.log(x+t)-math.log1p(x))/den
        moment1=lambda x:(math.log1p(x)-t*math.log(x+t))/den
    else:
        moment0=primitive
        moment1=lambda x:(math.log1p(x)-math.log1p(t*x))/den
    lo=hi=0.
    x=0.;prev,g=values(0.)
    for j in range(1,k+1):
        u=(j/k)**2
        end,gu=values(u)
        chord=(end-prev)/(u-x)
        w=moment0(u)-moment0(x) if x else 0.
        wx=moment1(u)-moment1(x)
        lo+=prev*w+chord*(wx-x*w)
        hi+=prev*w+g*(wx-x*w)
        x,prev,g=u,end,gu
    return np.array([lo,hi])


def main():
    full=experiments([z[0] for z in physical_blocks()],8)
    local=experiments(marginal_blocks(),4)
    power=16
    ss=2.**(np.arange(-10*power,10*power+1)/power)
    g=np.array([risks(full,s) for s in ss])
    h=2*np.array([risks(local,s) for s in ss])
    assert min(g-h)>-1e-10
    ds=np.diff([primitive(s) for s in ss])
    tails=8/(1024*math.log(2))
    low=sum(np.maximum(0,g[:-1]-h[1:])*ds)
    high=sum((g[1:]-h[:-1])*ds)+tails
    estimate=float(np.sum(.5*((g-h)[1:]+(g-h)[:-1])*ds))
    exact=0.0218758931985531
    assert low<exact<high
    assert max(abs(estimate-exact),0.)<4e-4
    k=48
    global_bounds=grid_bounds(full,k)+grid_bounds(full,k,True)
    block_bounds=grid_bounds(local,k)+grid_bounds(local,k,True)
    paired=[global_bounds[0]-2*block_bounds[1],global_bounds[1]-2*block_bounds[0]]
    assert paired[0]<exact<paired[1]
    assert paired[1]-exact<8*4/(k*k*math.log(2))
    selected=[]
    for m in (-4,-2,0,2,4):
        index=(m+10)*power
        selected.append(dict(odds=float(ss[index]),full_risk_sum=g[index],
                             clean_block_risk_sum=h[index],observed_loss=g[index]-h[index]))
    return dict(quadratic_grid=dict(k=k,number_of_positive_odds=2*k-1,
                       full_cmi_bounds=global_bounds.tolist(),
                       twice_local_cmi_bounds=(2*block_bounds).tolist(),
                       signed_cut_bounds=paired),
                number_of_priors=len(ss),odds_range=[ss[0],ss[-1]],
                pointwise_minimum_loss=float(min(g-h)),selected_priors=selected,
                lower_Riemann_gap=float(low),upper_Riemann_gap=float(high),
                trapezoidal_integral_on_range=estimate,
                independent_entropy_gap=exact)


if __name__=='__main__':
    print(json.dumps(main(),indent=2))
