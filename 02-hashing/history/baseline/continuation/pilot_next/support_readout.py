"""True support-history entropy and binary square-root readout on 2 x 4 singlets.

All numbers printed are floating-point diagnostics. The accompanying
inequalities are proved for arbitrary inputs and exact original noise.
"""
import json
import math
from pathlib import Path
import sys
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'verification'))
from check_local_gain import PauliChannel, singlet_encoder, WORDS


def block_maps():
    channel = PauliChannel(.1)
    hw = np.eye(16)[:,[1,2,4,8]]
    # Orthonormal highest-weight vectors of j=0,1,2.
    one = hw @ np.linalg.svd(np.ones((1,4)),full_matrices=True)[2][1:].T
    frames = [singlet_encoder(),one,np.eye(16)[:,[0]]]
    maps=[]
    for j,frame in enumerate(frames):
        x = (frame.conj().T @ channel.isometries)*np.sqrt(channel.weights)[:,None,None]
        out=np.zeros((16,x.shape[1],x.shape[1],2,2),complex)
        for w,amplitude in zip(WORDS,x):
            y=sum((v!=0)<<(3-i) for i,v in enumerate(w))
            out[y]+=(2*j+1)*np.einsum('ia,jb->ijab',amplitude,amplitude.conj())
        maps.append(out)
    return maps


def logical():
    t=1/8
    a=(1-2*t*t)/(1+2*t*t)
    b=2*t/(1+2*t*t)
    plus=np.array([1,1j])/math.sqrt(2)
    minus=plus.conj()
    v=np.kron(plus,plus)
    w=a*np.kron(minus,minus)+b*(np.kron(plus,minus)+np.kron(minus,plus))
    return (np.stack([v,w])/math.sqrt(2)).reshape(2,2,2)


def physical_blocks():
    v=logical()
    maps=block_maps()
    for left in maps:
        for right in maps:
            a,b=left.shape[1],right.shape[1]
            all_rb=np.einsum('rac,sbd,uijab,vklcd->uvriksjl',v,v.conj(),left,right,
                             optimize=True).reshape(256,2*a*b,2*a*b)
            # beta is scalar on the joint multiplicity spaces.
            ltotal=left.sum(axis=0)
            rtotal=right.sum(axis=0)
            lb=np.einsum('iiaa->',ltotal).real/(2*a)
            rb=np.einsum('iiaa->',rtotal).real/(2*b)
            summed=all_rb.sum(axis=0).reshape(2,a*b,2,a*b)
            bstate=np.trace(summed,axis1=0,axis2=2)
            spec,U=np.linalg.eigh(bstate)
            yield all_rb,spec/(lb*rb),U


def entropy_unnormalized(m):
    vals=np.linalg.eigvalsh(m)
    assert vals.min()>-2e-12
    pos=np.maximum(vals,0)
    return -np.sum(pos*np.log2(np.maximum(pos,1e-300)))


def entropy_blocks(arr):
    return float(sum(entropy_unnormalized(a) for a in arr))


def node(left,right):
    sigma=left+right
    vals,v=np.linalg.eigh(sigma)
    keep=vals>max(0,vals[-1]*2e-13)
    if not keep.any(): return 0.
    inv=(v[:,keep]/np.sqrt(vals[keep]))@v[:,keep].conj().T
    return max(0,2*np.trace(left@inv@right@inv).real)


def stats(threshold,good):
    # e_i are computed on unnormalized prefix blocks; normalize once at the end.
    prefix=np.zeros(8)
    without_prefix=np.zeros(8)
    hy=hf=fy=mass=0.
    false_positive=1/27
    h2=lambda x: -x*math.log2(x)-(1-x)*math.log2(1-x)
    for all_rb,ratio,v in physical_blocks():
        ok=(ratio<=threshold+1e-11)
        if not good: ok=~ok
        if not np.any(ok):continue
        proj=np.kron(np.eye(2),v[:,ok])
        arr=proj.conj().T@all_rb@proj
        summed=arr.sum(axis=0)
        m=np.trace(summed).real;mass+=m
        ent=entropy_unnormalized(summed)
        hy+=entropy_blocks(arr)-ent
        weights=np.trace(arr,axis1=1,axis2=2).real
        fy+=sum(w*(8-bin(y).count("1"))*h2(false_positive) for y,w in enumerate(weights))
        flags=arr.copy().reshape((2,)*8+arr.shape[1:])
        for i in range(8):
            at=np.moveaxis(flags,i,0)
            at[1]+=false_positive*at[0]
            at[0]*=(1-false_positive)
        hf+=entropy_blocks(flags.reshape(arr.shape))-ent
        for i in range(8):
            sides=arr.reshape(1<<i,2,1<<(7-i),*arr.shape[1:]).sum(axis=2)
            prefix[i]+=sum(node(a,b) for a,b in sides)
            without_prefix[i]+=node(*sides.sum(axis=0))
    if mass<1e-14:return dict(mass=0.)
    y=hy/mass;c=(hf-fy)/mass
    e=prefix/mass;e0=without_prefix/mass
    assert (1-false_positive)*sum(e)/(2*math.log(2))<=c+2e-10
    assert -8*math.log2(1-e.mean())<=y+1e-10
    assert y<=8*h2(e.mean())+1e-10 and c<=y+1e-10
    return dict(mass=float(mass),support_entropy=y,cmi=c,
                prefix_error=e.tolist(),mean_prefix_error=float(e.mean()),
                mean_single_site_readout_error=float(e0.mean()),
                collision_entropy_lower=-8*math.log2(1-e.mean()),
                Fano_upper=8*h2(e.mean()))


if __name__=='__main__':
    out={str(t):{k:stats(t,k=='good') for k in ('good','bad')} for t in (2,1.5)}
    assert abs(out['2']['good']['mass']-1)<1e-10
    assert abs(out['1.5']['good']['mass']+out['1.5']['bad']['mass']-1)<1e-10
    print(json.dumps(out,indent=2))
