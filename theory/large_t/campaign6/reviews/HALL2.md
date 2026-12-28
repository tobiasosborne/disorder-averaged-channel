# Internal challenge of the Hall chapter

Working mathematical review of [HALL](../synthesis/HALL.md), snapshot
`cb02aa14160c3e293f4d92f6f577a9dfb9cbaa22`. All derivations here are unrefereed. This is not a formal referee report. No change of status.

## Executive findings

* **Derived here.** The coefficient \(1/250\) per unit at onset 55000 survives a separate arithmetic check below. The cut and neighbourhood quantifiers at the centre must be distinguished.
* **Open.** Neither a pass of a benchmark centre test nor an upper bound of four exceptional energies is assumed. The auxiliary ensembles do not have the prescribed nearest-neighbour hopping and additive disorder.

The inputs from the record are `me-spectral` (A1), `me-gap` (A2), `me-moments` (A3), `me-certificate` (A4, with the computer-assisted limits in §0) and `mk-marker` (A5) in [REVIEW58 §6](../../REVIEW58.md), subject to [PENDING5](../../../../consolidation/audit/PENDING5.md). In particular A5 alone does not supply quantisation on the larger domain in §2. I use the notation and equation numbers of HALL.

## 1. Independent constant check for §4

**Claim.** Given the first inequality of (4.1), its advertised finite-radius consequence (4.2) holds for the stated envelope and integral marker.

⟨1⟩1. Put \(z=e^{-1/500}\). In either differentiated direction the two sums are \(2z^n z(1+z)/(1-z)^3\) and \((1+z)/(1-z)\), by differentiating the geometric series twice. Multiplication by \(4\cdot200008\) bounds \(\Delta_n^2\) since the entries of a projection have modulus at most one. For \(n=30000\), use \(1/(1-z)\le501\) and \(e>2718/1000\) to get
\[
 16000^2\Delta_n^2
 \le 16000^2\cdot32\cdot200008\cdot501^4(1000/2718)^{60}<91/100.
\]
The last comparison is integer cross multiplication.

⟨1⟩2. The lower bound on \(\log 3\) in §4 gives
\((13/9)(6-3\log 3)-(1406/1000)^4<-340107043/187500000000\).
Thus \(\alpha_*^2<2\), \(\beta_*<1791/1000\) using \(\pi>3.14159\). Suppose \(k=|c|\ge1,\ m\ge55000,\ m^2D_m\le k/250\). Multiply \(p,q\) by \(\sqrt{250/k}\). The first becomes at most \((578/1000)(6/11)+1/1000<317/1000\). For the second,
\[
 (1791/1000)^2+(3/11)^2-(1812/1000)^2=-155223/121000000,
\]
so its scaled value is below \(1814/1000\) including the error.

⟨1⟩3. **QED.** The scaled right side in (4.1) is then less than
\((88/7)[(317/1000)^2+6(1814/1000)^2]=43656943/175000<250\),
contradicting the scaled left side. Monotonicity toward smaller radii and positivity for \(k=0\) give the rest.
