# Exact split defect and why clipping negative marginals does not fix it

Let \(\rho_{AC}\) be any input to two independent physical blocks,
with outputs \(B,D\) and complementary outputs \(E,F\). For
\(T_\lambda=\lambda I_c-(\lambda-1)S\), direct entropy expansion gives

\[
\boxed{T_\lambda(\rho_{AC})-T_\lambda(\rho_A)
-T_\lambda(\rho_C)
=(\lambda-1)I(A:C)-\lambda I(B:D)+\lambda I(E:F).}
\tag{1}
\]

All mutual informations refer to the same state before or after the
product Stinespring isometry. Data processing implies the crude upper
bound \((2\lambda-1)I(A:C)\), but the input correlation can be
extensive even when the full physical input is a singlet.

Write

\[
h=H(4/5,1/15,1/15,1/15)-1
=0.0389205950\ldots>0,
\quad A_\lambda=(\lambda-1)+\lambda h.
\tag{2}
\]

For \(r\) maximally mixed physical input qubits,

\[
T_{r,\lambda}(\pi_r)=-A_\lambda r.
\tag{3}
\]

## 1. Pure global singlets already have a linear split defect

Take \(n\) physical singlets, each crossing from the left block to
the right block. The full \(2n\)-qubit input is pure and globally
spin zero, so \(T_{2n,\lambda}=0\). Each half is \(\pi_n\).
Hence the split defect in (1) is exactly

\[
2A_\lambda n.
\tag{4}
\]

For \(\lambda=2\), the coefficient is
\(2+4h=2.1556823801\ldots\). Thus neither exact global spin zero
nor polynomially many spin labels implies pointwise marginal
tensorization with a logarithmic remainder.

This does **not** refute the optimized statement
\(a_{2n,\lambda}\le2a_{n,\lambda}+O(\log n)\), since the two
local optimized maxima are nonnegative rather than the negative values
in (3).

## 2. Positive global objectives defeat positive-part clipping as well

The already proved equality
\(\sup_n a_{n,\lambda}/n=Q(N)>0\), for each fixed finite
\(\lambda\), ensures that some even physical singlet block
\(\rho_0\) on \(k\) qubits has

\[
t_0=T_{k,\lambda}(\rho_0)>0.
\]

For an integer \(m\), put \(m\) independent copies of \(\rho_0\)
inside each half, and append \(r\) singlet pairs crossing the cut.
The full input is

\[
\rho^{(m,r)}
=\rho_0^{\otimes m}\otimes\rho_0^{\otimes m}
\otimes\Phi_{\rm singlet}^{\otimes r},
\]

with \(n=mk+r\) physical qubits in each half. It is an exact global
singlet, and additivity on independent inputs gives

\[
T_{2n,\lambda}(\rho^{(m,r)})=2mt_0,
\qquad
T_{n,\lambda}(\rho_A)=T_{n,\lambda}(\rho_C)
=mt_0-A_\lambda r.
\tag{5}
\]

Choose an even \(r>mt_0/A_\lambda\), with \(r=O(m)\), so both
half-block sizes can be taken even. Then each marginal objective is
strictly negative, while the full objective is positive and proportional
to the physical block length. Consequently no fixed constant \(C\)
can make

\[
T_{2n,\lambda}(\rho)
\le[T_{n,\lambda}(\rho_A)]_+
+[T_{n,\lambda}(\rho_C)]_++C\log_2(n+1)
\tag{6}
\]

hold for all singlet inputs. This removes the possible loophole of
discarding negative marginal terms before applying the pointwise bound.

The local marginals in this construction are already invariant under
collective half rotations. A half SU(2) twirl preserves both marginals
exactly and changes the global objective by only \(O_\lambda(\log n)\).
Therefore the extensive failure in (6) also survives that twirl, which
removes fusion-label coherence. The remaining obstruction can reside in
the multiplicity correlations.

Again, (6) is pointwise and differs from a bound on independently
optimized local inputs. It is not a counterexample to the optimized M.
A correct optimized proof must either change the local comparison state
or use a global coding argument; it cannot identify the local optimizer
with the given physical marginals.
