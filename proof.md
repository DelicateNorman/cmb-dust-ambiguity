# How much CMB polarization can warm dust hide?

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
Equal proposers. A new problem in microwave foreground separation, with partial results for review.

## 1. A question about spectra, before map making

Consider one direction on the sky and one linear polarization component. A line of sight through warm dust adds polarized emission from layers at different temperatures. Two layers with perpendicular polarization directions can cancel in Stokes $Q$ even when both are bright in total intensity.

Suppose the **whole spectrum on a fixed band** is measured to uniform accuracy. By how much can two models disagree on the amplitude of the cosmic microwave background (CMB) polarization, while agreeing within that accuracy on their combined spectra? We impose a bound on the total absolute dust weight, but no fixed number of layers or prior on their angles.

Our question is the sharp exponent relating the largest such ambiguity to spectral accuracy. The number is not fixed just by the existence of a unique decomposition from perfect data. In this model, arbitrarily many warm layers can approximate the spectral shape of a colder signal on the band. The issue is the cost in absolute dust weight.

We give two analytic bounds on the exponent and a separate, very tight certificate at one finite error level. The latter consists of four dust layers acting against a change in CMB amplitude and a linear combination of four frequencies bounding **every** such change. The certificate is checked over continuous intervals.

This is an idealized component-separation question. It is not an estimate of a tensor-to-scalar ratio, a claim about actual dust complexity, or a forecast for a particular experiment.

\newpage

## 2. Normalization and physical assumptions

Set $x=h_{\rm P}\nu/(k_{\rm B}T_0)$, with $T_0$ the CMB temperature. Use $1\le x\le6$, roughly 57–341 GHz for $T_0=2.7255$ K. Divide the polarized specific intensity by $(2h_{\rm P}\nu^3/c^2)x$.

A linearized CMB temperature signal has shape $T_0\partial_T B_\nu(T_0)$, where $B_\nu$ is Planck radiance. In these units its spectral column is
$$
                 g(x)=\frac{e^x}{(e^x-1)^2}.
$$
Use optically thin modified blackbodies for dust with emissivity proportional to $x^2$. Write $b=T_0/T$ for inverse relative dust temperature. A layer has normalized spectrum proportional to
$$
                 k(bx)=\frac{bx}{e^{bx}-1},
                 \qquad 1/8\le b\le1/5 .
$$
Indeed the normalized radiance is proportional to $x/(e^{bx}-1)$; the factor $1/b$ is included in the layer weight. This weight is the layer's low-frequency coefficient in the normalized units since $k(0)=1$.

In Stokes $Q$ the coefficient contains $\cos(2\psi)$ for polarization angle $\psi$. A signed weight can be realized by a positive polarized intensity with the appropriate angle. Even when the two skies have identical dust intensity spectra and zero dust $U$, a signed difference is possible: split each absolute weight equally between the skies, using angles $0$ and $\pi/2$ in opposite orders according to its sign. Unpolarized intensity can be included equally in both.

See [1–3] for the physics of spectral mixing. The temperature interval, common index two and deterministic budget here are model choices, not observational constraints inferred in those papers.

\newpage

## 3. The proposed problem

Let $X=[1,6]$, $B=[1/8,1/5]$. Take real finite signed Borel measures on $B$ with total variation norm $\|\cdot\|_{\rm TV}$. Set
$$
 (K\mu)(x)=\int_B k(bx)\,d\mu(b).
$$
Normalize the budget for the **difference** of dust coefficients to one. Define
$$
 \Omega(\epsilon)=\sup\{|A|:\ \|\mu\|_{\rm TV}\le1,\
             \|Ag+K\mu\|_{C(X)}\le\epsilon\},
$$
where the last norm is the supremum of absolute values over the entire band. $A$ denotes the CMB amplitude difference in the same budget units. With individual dust budgets $1/2$ and individual uniform data errors $\epsilon/2$, the formula gives exactly the maximum possible separation: take opposite half-differences and the midpoint data. No spatial prior, stochastic noise law or restriction on the number of temperatures is imposed.

**Question.** Does the limit
$$
                 \boxed{\lim_{\epsilon\downarrow0}
                   \frac{\log\Omega(\epsilon)}{\log\epsilon}}
$$
exist? If so, determine it. If not, determine the liminf and limsup separately. Use natural logs. A characterization with provably converging upper and lower enclosures would suffice.

A change of units or any fixed continuous positive reweighting of the frequency norm on $X$ changes the tolerance by at most fixed factors. Such factors do not affect these exponents. The finite-error numbers below, however, use precisely the stated normalization.

This question concerns a distinguished colder spectral column in a signed mixture problem. It does not ask to recover the temperature distribution itself.

\newpage

## 4. Partial results

Write $\alpha_-$ and $\alpha_+$ for the liminf and limsup in §3. We obtain the following bounds:
$$
 0.94458 < \alpha_{\rm obs}
 \le \alpha_- \le \alpha_+
 \le \alpha_{\rm mix} < 0.96172 .
$$
The constants are defined in §§9 and 12. Note the order reversal: a bound **above** on $\Omega$ gives a bound **below** on its logarithmic exponent. The two arguments use different polynomial approximations and do not identify the sharp exponent.

At every positive error level an optimal dust mixture and an optimal separating linear filter exist, both with finite support. Yet a fixed bound on the number of dust layers gives only $O(\epsilon)$ ambiguity. Thus the number of layers required by any optimal mixture diverges as $\epsilon\downarrow0$.

At one illustrative tolerance, two independent computations certify
$$
   9.518901345823747476
       <10^6\,\Omega(10^{-6})<
   9.518901345823747478 .
$$
This is a statement for the full intervals of frequencies and temperatures, not a grid estimate. It is much more precise than needed for physical interpretation; its use is to benchmark methods for computing both sides of the ambiguity problem.

For perfect spectral data, equality $Ag+K\mu=0$ on $X$ extends to all $x>0$ by real analyticity. The integral is bounded near zero, while $g(x)\sim x^{-2}$. Hence $A=0$. This exact identifiability argument supplies no bound at a positive tolerance. The upper estimate below is a quantitative continuation argument, taking account of a term odd in $x$ which obstructs working directly with even analytic functions.

\newpage

## 5. A dual formulation with no gap

For a real signed measure $w$ on $X$, put
$$
        (K^*w)(b)=\int_X k(bx)\,dw(x).
$$
For each $\epsilon>0$,
$$
 \Omega(\epsilon)=
 \min_{\int_X g\,dw=1}
   \left(\epsilon\|w\|_{\rm TV}+\|K^*w\|_{C(B)}\right).
$$
Any filter with unit gain gives the upper bound by integration of the primal constraint. To prove equality, consider the closed convex symmetric set
$$
 \mathcal C=K\{\|\mu\|_{\rm TV}\le1\}
             +\epsilon\{f\in C(X):\|f\|_\infty\le1\}.
$$
The first summand is compact by weak-star compactness and uniform equicontinuity, so the sum is closed. It is bounded and contains a ball about zero. The last point on its positive $g$-ray is $\Omega(\epsilon)g$, with $\Omega(\epsilon)>0$, and belongs to the set. In particular the primal optimum is attained.

A supporting real functional there exists by separation from the open interior. By the representation theorem for $C(X)$ it is a finite measure. Its support value is positive because the set contains a ball. Normalize its pairing with $g$ to one. The support value is then $\Omega(\epsilon)$, and taking the supremum on the two summands separately gives the displayed formula.

This duality is specific to the uniform deterministic criterion and total absolute weight. Quadratic penalties or a covariance model for noise would give other dual costs. A dual filter supplies a bound on the ambiguity between two spectra, regardless of what estimator might be applied to the data.

\newpage

## 6. Finite supports at a fixed tolerance

We use an even meromorphic function
$$
 H(z)=\frac{\sqrt z}{2}\coth\frac{\sqrt z}{2}
      =1+2\sum_{j\ge1}\frac{z}{z+4\pi^2j^2}.
$$
The expansion follows by logarithmic differentiation of the Euler product for $\sinh$. It is locally normally convergent away from its poles. In particular
$$
 k(bx)=H(b^2x^2)-bx/2,\qquad
 H(z)=\sum_{i\ge0}h_i z^i\quad(|z|<4\pi^2),
$$
where $h_0=1$ and $h_i=2(-1)^{i-1}\zeta(2i)/(4\pi^2)^i$ for $i>0$. Every coefficient is nonzero.

Take an optimal positive amplitude, mixture and filter from §5. Equality in both integral bounds forces the filter to be supported where the residual has absolute value $\epsilon$, and the mixture where $|K^*w|$ equals its maximum. Both contact sets are finite:

- The residual is real analytic on a neighborhood of $X$. It cannot be constant, by its pole at zero and analytic continuation along the positive axis.
- $K^*w$ is real analytic near $B$. Constancy would extend to zero and imply $\int x^{2i}\,dw=0$ for every $i\ge1$ by the expansion above. These powers span a dense subspace of $C(X)$: approximate $f(x)/x^2$ by polynomials in $x^2$. This would make $w=0$, contradicting its gain.

For either function an infinite contact set on the compact interval would force constancy by the identity theorem. This proves finite support. It does not give a uniform support size or assert a four-point optimizer at the tolerance in §4.

\newpage

## 7. Why a fixed layer count changes the answer

Fix a positive integer $d$. There is $c_d>0$ such that $g$ has distance at least $c_d$ from every span of at most $d$ dust columns in $C(X)$. Coefficients may even be unbounded and temperatures may approach one another.

Order $d$ nodes $b_1\le\cdots\le b_d$ in $B$, allowing equality. Let $D_j$ be the divided difference in $b$ at the first $j$ nodes of $k(bx)$, for $1\le j\le d$. These functions depend continuously on the nodes even at collisions. For example use the Cauchy integral of
$$
              \frac{k(zx)}{\prod_{i=1}^j(z-b_i)}
$$
divided by $2\pi i$ on a common contour in the right half-plane around $B$. For distinct nodes the divided differences are a basis of the original span.

For any node list the $D_j$ are independent. A linear relation would annihilate every even power $b^{2i}$ under the corresponding combination of divided-difference functionals, by expansion at $x=0$ using §6. Polynomials in $b^2$ prescribe arbitrary jets at the distinct nodes through their multiplicities minus one, by Hermite interpolation and $b>0$. The functionals are independent on those jets: apply them to the Newton polynomials $\prod_{i<l}(b-b_i)$ for $l=1,\ldots,d$. The resulting matrix is the identity. Also $g$ is independent of all the $D_j$ by its pole.

Compactness of the node lists and of the unit sphere of coefficient vectors now gives a positive uniform lower bound on the norm of a unit combination of $g,D_1,\ldots,D_d$. This proves the distance claim, padding a shorter distinct list if needed. Hence the ambiguity for at most $d$ atoms is at most $\epsilon/c_d$. The lower construction of §12 grows relative to $\epsilon$, so no fixed support bound suffices.

\newpage

## 8. A coefficient test that removes a square root

On a positive interval $I=[a,b]$ write $c=(a+b)/2$, $h=(b-a)/2$ and
$$
 L_I(r)=\operatorname{arcosh}((c+r)/h),\qquad r\ge0 .
$$
This is the log of the Bernstein ellipse parameter for the left point $-r$. Use coefficients
$$
 C_n(f)=\pi^{-1}\int_0^\pi f(c-h\cos v)\cos(nv)\,dv .
$$
They have norm at most one. Analyticity on and inside the ellipse of log parameter $l>0$ with modulus bounded by $M$ gives $|C_n|\le M e^{-nl}$, by the Laurent expansion in the circle variable. The series uses $C_0$ and twice the higher coefficients.

Put $q=e^{-L_I(0)}$. By the geometric cosine series,
$$
 C_n((s+u)^{-1})=\frac{e^{-n L_I(u)}}{\sqrt{(c+u)^2-h^2}}.
$$
For $n\ge1$, set $S_n=-C_n(\sqrt{s})$. Integrate the resolvent formula using $\sqrt{s}=\pi^{-1}\int_0^\infty u^{-1/2}s/(s+u)\,du$. With $d=L_I(0)$ and $v=L_I(u)-d$ this gives
$$
 S_n=\frac{q^n}{\pi}\int_0^\infty
        \sqrt{h(\cosh(d+v)-\cosh d)}\, e^{-nv}\,dv .
$$
In particular $S_n\asymp q^n n^{-3/2}$ and
$qS_n-S_{n+1}\asymp q^{n+1}n^{-5/2}>0$ in the sense of positive two-sided bounds. Indeed the square root is comparable to $\sqrt v$ up to one; the difference inserts $1-e^{-v}$, comparable to $v$ there. Beyond one the square root grows at most as $O(e^{v/2})$, giving exponentially small tails.

\newpage

## 9. Bounding the hidden amplitude from above

Put $y=x^2$, $J=[1,36]$, $\Lambda=100\pi^2$. Define
$$
 s=\frac{y}{(\sqrt{\Lambda+y}+\sqrt\Lambda)^2},\quad
 y(s)=\frac{4\Lambda s}{(1-s)^2},\quad I=s(J).
$$
The inverse maps the unit disk onto the plane cut from $-\Lambda$ to $-\infty$ (square the right-half-plane coordinate $(1+s)/(1-s)$ and subtract one, with scale $\Lambda$). All poles of $H(b^2y)$ lie on that cut.

Multiply the residual by $1-s$. Each dust column becomes an analytic function of $s$ in the disk plus a multiple of $\sqrt s$, by §6. The analytic parts are uniformly bounded on every compact subdisk. The CMB column becomes
$$
 (1-s)g(\sqrt{y(s)})=\frac{1}{4\Lambda s}+\text{analytic remainder}
$$
on some ellipse strictly larger than the one through zero: $g(\sqrt y)=1/(4\sinh^2(\sqrt y/2))$ has its next pole at $-4\pi^2$. The ellipse through zero lies inside the disk since its right vertex is the sum of the endpoints of $I$, less than one.

Use §8 on $I$ and apply $C_{n+1}-(S_{n+1}/S_n)C_n$. It kills the square root, has norm at most two, and on the CMB column has magnitude at least a constant times $q^n/n$ for large $n$, since the analytic remainder decays strictly faster. For any log ellipse parameter $l$ below the one $D$ through $+1$, this gives
$$
       |A|q^n/n\le C_l(\epsilon+e^{-nl}).
$$
Taking $n=\lceil\log(1/\epsilon)/l\rceil$ and then $l\uparrow D$ yields
$$
 \alpha_-\ge\alpha_{\rm obs}=1-L_I(0)/D,\qquad
 D=\operatorname{arcosh}((1-c_I)/h_I).
$$

\newpage

## 10. Making a polynomial with dust moments

We now construct ambiguous skies for arbitrarily small errors. Use $t=b^2\in T=[1/64,1/25]$ and still $y=x^2\in J=[1,36]$. Measures in $t$ push forward by the positive square root with their norm unchanged. Fix $r=1/25$. Use the constants
$$
 d=L_J(0)=\log(7/5),\quad U=L_J(4\pi^2/r),\quad
 V=L_T(r),\quad W=L_T(4\pi^2/36).
$$
Here $0<d<U$ and $0<V<W$.

Write $G(y)=g(\sqrt y)$. Its degree $m$ Chebyshev truncation on $J$, say $p(y)=\sum_{i=0}^m p_i y^i$, has uniform error $O(e^{-dm})$. Indeed its coefficients are $O(e^{-dj})$ by the pole $1/y$ and a remainder analytic on a larger ellipse. Moreover
$$
               \sum_{i=0}^m |p_i|(4\pi^2/r)^i
                       \le C e^{(U-d)m}.
$$
Each basis polynomial $\mathcal T_j((c_J-y)/h_J)$ has all roots positive, so the sum of absolute monomials at a radius equals its value at the negative radius. At $-4\pi^2/r$ this is $\cosh(jU)$. Sum with the coefficient bounds.

For functions analytic on $|t|\le r$ define
$$
                    E_m f=\sum_{i=0}^m
                             \frac{p_i}{h_i}[t^i]f(t),
$$
with $h_i$ from §6. By Cauchy's estimate and $|h_i|^{-1}\le(4\pi^2)^i$, its norm for the disk supremum is at most $C e^{(U-d)m}$. In particular $E_m H(ty)=p(y)$. This functional acts at zero, outside $T$; we must replace it by a real measure supported on $T$.

\newpage

## 11. Moving the functional to real temperatures

Take $C_j$ on $T$ and write $P_j(t)=\mathcal T_j((c_T-t)/h_T)$. Let
$$
             R_n f=C_0(f)+2\sum_{j=1}^n C_j(f)P_j .
$$
On $|t|\le r$, $|P_j(t)|\le e^{jV}$ by the same positive-root argument. Put $M_m=e^{(U-d)m}$. Thus $E_mR_n$ has norm at most $C M_m e^{nV}$ on continuous functions on $T$.

To cancel the odd term of the dust exactly, use the signed measure acting by
$$
 \ell(f)= E_m R_n f-
         \frac{E_m R_n \sqrt{t}}{C_{n+1}(\sqrt{t})}\,C_{n+1}(f).
$$
All coefficients are real and §8 guarantees a nonzero denominator. Put $a=L_T(0)<V$. The numerator is bounded by $C M_m e^{(V-a)n}$ since the square-root coefficients are $O(e^{-aj})$. The denominator has magnitude comparable to $e^{-a(n+1)}(n+1)^{-3/2}$. Hence
$$
                   \|\ell\|_{\rm TV}\le C (n+1)^{3/2} M_m e^{Vn}.
$$

For any $V<w<W$, all functions $f_y(t)=H(ty)$, $y\in J$, are uniformly bounded and analytic on the closed ellipse of log parameter $w$ and its interior. Consequently $|C_j(f_y)|\le C_w e^{-wj}$. The Chebyshev tails on the disk $|t|\le r$ are bounded by $C_w e^{-(w-V)n}$: the series agrees with $f_y$ by analytic continuation, since that disk lies inside the ellipse. This follows also from the focal-distance sum, maximized on the disk at $-r$.

\newpage

## 12. Paying for the mixture

Applying $E_m$ to the truncation error and using the same $C_{n+1}$ estimate for the correction in §11 gives
$$
        |\ell(f_y)-p(y)|\le
              C_w (n+1)^{3/2} e^{(U-d)m-(w-V)n}.
$$
Since $\ell(\sqrt t)=0$, $\ell(f_y)$ is exactly the action on the full dust kernel. Choose any $\lambda>U/(w-V)$ and set $n=\lceil\lambda m\rceil$. The right side is $O(e^{-dm})$. Including the polynomial approximation error, we have represented the CMB column within $C_1e^{-dm}$ using a signed dust measure of norm at most
$$
             M'_m=C_2(m+1)^{3/2}e^{(U-d+\lambda V)m}
$$
for fixed sufficiently large constants.

Use amplitude $A_m=1/M'_m$ and the **negative** of this measure divided by $M'_m$. It follows that
$$
       \Omega(\epsilon_m)\ge A_m,\qquad
       \epsilon_m=C_1e^{-dm}A_m .
$$
For $\epsilon_{m+1}\le\epsilon\le\epsilon_m$ one still has $\Omega(\epsilon)\ge A_{m+1}$. The consecutive logarithmic scales have ratio tending to one. Taking logarithms with their correct signs,
$$
               \alpha_+\le 1-\frac{d}{U+\lambda V}.
$$
Let $\lambda$ decrease to $U/(w-V)$ and then $w$ increase to $W$. We get
$$
            \boxed{\alpha_+\le\alpha_{\rm mix}
                     =1-\frac{d(W-V)}{UW}} .
$$
This argument bounds the limsup for all small tolerances, not just along a subsequence. Since $\alpha_{\rm mix}<1$, $\Omega(\epsilon)/\epsilon$ tends to infinity, completing the layer-count deduction of §7.

\newpage

## 13. What changes for a finite instrument?

The number of frequencies in an optimal filter must also grow without bound. Here is a direct way to see the finite-channel obstruction.

Fix $d$ and choose at most $d$ distinct frequencies. Take a signed filter $w$ on them. Reexpress $w$ in the basis of successive divided-difference functionals on its ordered frequency nodes. If $u$ is its vector of coefficients in this basis, then
$$
       \|K^*w\|_{C(B)}\ge c'_d |u|,\qquad
       \left|\int g\,dw\right|\le C'_d |u| .
$$
Indeed the functions of $b$ obtained by taking those divided differences in $x$ of $k(bx)$ remain independent as frequencies collide. The proof in §7 works with the variables interchanged, now expanding at $b=0$. Compactness gives the lower constant. The divided differences of $g$ stay bounded since $g$ is analytic near $X$, giving the upper constant. Take the worst constants over sizes one through $d$.

Thus every unit-gain filter with at most $d$ frequencies has positive leakage bounded away from zero independently of spacing. This cannot be optimal once $\Omega(\epsilon)$ is sufficiently small.

In fact if only those frequencies are observed, there is an exact positive ambiguity even at zero tolerance. In the finite data space the image of the dust unit ball is compact, convex and symmetric. Its support function dominates $(c'_d/C'_d)|\int g\,dw|$ by the inequalities above. By separation this puts the whole corresponding segment of the sampled CMB column inside that ball's image.

These results reconcile the continuous-band limit with finite optimality. At each fixed positive tolerance, taking the support of a dual optimum suffices to attain the same ambiguity bound as the whole band. A single fixed number of channels cannot do this all the way to perfect precision.

\newpage

## 14. A finite-error benchmark

Here $\epsilon=10^{-6}$. For dust atoms $(b_i,p_i)$, positive amplitude $A$, frequency atoms $(x_j,w_j)$ and leakage bound $L$, check
$$
\begin{aligned}
 &\sum |p_i|\le1,\qquad
   |Ag(x)+\sum_i p_i k(b_i x)|\le\epsilon\quad (x\in X),\\
 &|\sum_j w_j k(b x_j)|\le L\quad (b\in B),\qquad
   G_*=\sum_j w_j g(x_j)>0.
\end{aligned}
$$
The first row proves a lower bound $A$. Integrating the data inequality with the filter in the second row bounds $\Omega$ by
$$
                       (L+\epsilon\sum|w_j|)/G_* .
$$
This does not require exact unit gain in decimal arithmetic.

Here are approximate nodes and weights, for orientation only:
$$
\begin{array}{rr|rr}
 b_i&p_i&x_j&w_j\\\hline
 0.125000& 0.154773&1.000000& 2.432034\\
 0.144122&-0.321164&1.492773&-3.433471\\
 0.181585& 0.345219&3.406648& 1.284036\\
 0.200000&-0.178845&6.000000&-0.283120
\end{array}
$$
The machine-readable certificate contains the full rational decimals. We found initial guesses by linear programming on grids of 301 frequencies and 121 inverse temperatures, then refined the two sets of alternating contacts and boundary values using high-precision Newton iteration. We scaled the primal construction slightly down and allowed slack in $L$.

The verification does not assume an alternation theorem, correct grid extrema, convergence of the search method, or exact stationarity of the rounded nodes.

\newpage

## 15. Continuous verification with integers

For the first inequality over $X$ put $u=x/6\in[1/6,1]$; for the second over $B$ put $u=5b\in[5/8,1]$. To test both signs multiply by the positive product of denominators. For the first test include two copies of $e^{6u}-1$ for the CMB denominator. For each dust or filter term with argument $a u$ include one factor $e^{a u}-1$.

Expand each cleared expression (budget plus or minus response, times the denominator). The resulting terms have the form
$$
                  c\,u^j e^{v u},\qquad j=0,1 .
$$
In each test $0\le v\le18$ and $\sum |c|\le10^4$, checked directly. Retain total degrees through $N=130$. Since $0\le u\le1$, the omitted absolute sum is bounded by
$$
             2\cdot10^4\,18^{130}/130! <10^{-50},
$$
using the ratio of successive terms. Subtract $10^{-50}$ from the constant term. Round each retained contribution down at scale $10^{74}$.

For power coefficients $p_j$ of this lower polynomial use degree-$N$ Bernstein coefficients
$$
                  B_i=\sum_{j=0}^i p_j
                            \frac{\binom{i}{j}}{\binom{N}{j}}.
$$
Round down again. Restrict to the required interval by de Casteljau subdivision at its left endpoint, then bisect as needed. All averaging weights are nonnegative, so downward rounding preserves lower bounds. Strict positivity of all coefficients on every leaf proves the interval test by the partition of unity. The two dust signs used 31 leaves each and the filter signs 31 and 30.

For $G_*$ bound $e^x$ by its degree-129 series and that sum plus $2x^{130}/130!$. Use monotonicity of $E/(E-1)^2$ for $E>1$ and the weight signs. The rational comparisons give §4.

\newpage

## 16. Independent enclosures without clearing denominators

A second checker works directly with $g$ and $k$ using Arb ball arithmetic at 224 bits. For a real interval midpoint consider a complex disk of radius $R$.

**Frequency test.** Use $R=1/2$. On the disk $\Re x\ge1/2$ and $|x|\le6.5$. Hence $|g(x)|\le(1-e^{-1/2})^{-2}<9$, and
$$
 |k(bx)|\le\frac{b|x|}{e^{b\Re x}-1}
         \le\frac{|x|}{\Re x}\le13 .
$$
With $A<1$ and the dust budget, 32 bounds the residual on the disk.

**Temperature test.** Use $R=1/16$ in $b$. Then $\Re b\ge1/16$, $|b|\le1/5+1/16$ and $|k(bx)|\le|b|/\Re b\le4.2$. The sum of absolute filter weights is below eight. We use 64 for the disk bound.

With disk bound $M$ and subinterval half-width $r\le R/8$, evaluate coefficients through degree 31 at the midpoint. Sum their magnitude bounds weighted by $r^j$ and add the Cauchy tail
$$
                    M(r/R)^{32}/(1-r/R).
$$
Bisect until each subinterval passes. The frequency check used 225 leaves, the inverse-temperature check 182. Direct interval evaluation of the gain completes the independent check of §4.

The verifier rejects increasing the proposed amplitude to $9.518902\cdot10^{-6}$, lowering the proposed leakage to $2.086239\cdot10^{-6}$, or placing an atom at $b=0.12499$. These controls test the supplied witnesses, not alternative choices of their other parameters.

\newpage

## 17. Sources, scope and open step

[1] L. Vacher et al., [How bad could it be? Modelling the 3D complexity of the polarised dust signal using moment expansion](https://arxiv.org/abs/2411.11649v2), §§2.1–2.2, especially (1), (2) and (6). These give the complex Stokes convention, superposition and the modified blackbody spectrum. Our normalization uses the low-frequency coefficient instead of a reference-channel amplitude.

[2] J.-P. Maillard et al., [Least response method to separate CMB spectral distortions from foregrounds](https://arxiv.org/abs/2401.13415v2), [Phys. Rev. D 109, 023523 (2024)](https://doi.org/10.1103/PhysRevD.109.023523). See (2)–(3), (7)–(8), (21)–(22) and (25). This is related work on bounded foregrounds and unit response with a quadratic criterion in frequency channels. Its target signals and loss differ from those in §3.

[3] S. Vinzl et al., [Galactic moments: Understanding polarized foregrounds complexity in the quest for CMB primordial B modes with LiteBIRD](https://arxiv.org/abs/2607.21247v1), 2026, §§1–2. For a different spectral-matching approach see H. V. Tran et al., [Optimizing spectral-matching component separation for measuring CMB B-mode polarization with a satellite mission](https://arxiv.org/abs/2610.02301v2), 2026, abstract and §3.

We have not located the precise exponent question in these works. The fixed emissivity index and band in §3 isolate a particular ambiguity. The model omits other foregrounds, instrumental bandpasses, beam effects and spatial information.

The upper argument controls analytic dust columns on a slit plane and does not use the full restrictions on how their singularities are related. The lower construction pays for extrapolation in temperature and truncation in frequency separately. Neither estimate is known to us to be sharp. The finite certificates do not permit extrapolating the exponent from one precision level.
