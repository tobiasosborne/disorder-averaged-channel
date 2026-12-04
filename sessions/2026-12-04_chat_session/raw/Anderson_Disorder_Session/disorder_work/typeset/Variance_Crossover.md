## Resolving an arbitrarily weak interaction in time

The variance coefficient has a further scaling limit. Let $\varepsilon\to0$, $\tau\to\infty$, $v\to0$ and $\tau v\to\lambda\in\mathbb R$. Assume the error in (P2) is $o(\varepsilon)$, for example $\tau\le\varepsilon^{-\alpha}$ for a fixed $\alpha<1/2$. Then in the bulk
$$
\frac{\operatorname{Var}_h C_h(t)}{\varepsilon}
  \longrightarrow \frac{2}{\sqrt\pi}B(\lambda),\qquad
B(\lambda)=\frac14\int_{-1}^1\sqrt{1-x^2}
       \left(1+\tfrac12\cos^4(\lambda x)\right)dx. \tag{P3}
$$
In particular $B(0)=3\pi/16$ and $\lim_{|\lambda|\to\infty}B(\lambda)=19\pi/128$. These are successive limits of the crossover law. Their ratio is $19/24$. The scaling variable has the physical magnitude $|\lambda|=|Vt|/2$ before taking the limit.

**$\langle1\rangle1$.** Formula (P2) applies with uniform constants on bounded sets of $v$, as seen in the bounds on the commutators and on the translated Lorentzians. The squared mean is $O(\varepsilon^2)$ in the stated time regime. It suffices to calculate the limit of $\int g_{\tau,v}^2$.

**$\langle1\rangle2$.** Write $r(u)=\sqrt{1+u^2}$. With weights $1/4,1/2,1/4$ at shifts $a=-1,0,1$, replace $r(u+av)$ by $r(u)+av r'(u)$ in the phase of $p_\tau$. Since $|r''|\le1$ and $\tau v^2\to0$, the phase error tends uniformly to zero. The amplitude $r(u+av)^{-2}$ can be replaced by $r(u)^{-2}$ with error tending pointwise to zero and with a common bound $C/(1+u^2)$. The same bound on the resulting squared functions gives convergence of the integrated error by dominated convergence. The remaining integrand is the square of
$$
\frac{1}{2r(u)^2}\big[1-\cos^2(\lambda r'(u))\cos(2\tau r(u))\big].
$$
Here the sine terms at opposite shifts cancel and $[1+\cos(2s)]/2=\cos^2 s$.

**$\langle1\rangle3$.** In the square, the terms with $\cos(2\tau r)$ and $\cos(4\tau r)$ integrate to zero in the limit. On each half-line the substitution $y=r(u)$ takes the integrable coefficients to integrable densities on $[1,\infty)$, so the Riemann–Lebesgue lemma applies even at the stationary point $u=0$. Replacing $\cos^2(2\tau r)$ by its mean $1/2$ leaves $[1+\cos^4(\lambda r')/2]/(4r^4)$. Put $x=r'(u)=u/r(u)$, so $du/r(u)^4=\sqrt{1-x^2}\,dx$. This is (P3).

**$\langle1\rangle4$.** The integral of $\sqrt{1-x^2}$ is $\pi/2$. At zero the fourth power is one. At large $|\lambda|$ its constant Fourier coefficient is $3/8$, and all the other coefficients integrate to zero by the same lemma. The two stated values and their ratio follow. $\square$

The approximately 21 percent change is a prediction for the disorder variance of the instantaneous infinite-temperature trace, within the joint limits just specified. Taking a time average of the trace in each sample and then computing a variance defines another experiment.
