# M04_time_series — exact short-time expansions with rigorous remainders (Taylor in t; hopping expansion)

Two deterministic, sampling-free expansions where the disorder average is done EXACTLY term by term
and the truncation error is a theorem.

(a) Taylor/moment expansion in t.
    P_in(t) = sum_{m,n} (-it)^m (it)^n / (m! n!) sum_{x in box} E[ <x|H^m|0> <0|H^n|x> ].
    The averaged moments are polynomials in W^2 with rational coefficients (uniform moments
    E v^{2k} = (W/2)^{2k}/(2k+1)); compute them exactly (rational arithmetic) to as high an order as
    you can: enumerate path pairs / use multivariate-polynomial or generating-function tricks; exploit
    that E factorises over sites. Rigorous remainder from ||H|| <= 4 + W/2. Deliver certified
    enclosures [lo, hi] (ball/interval arithmetic for the final evaluation) and the largest t at which
    the enclosure width is <= 1e-3, 1e-6, as a function of W and order N. How does the cost grow with N?

(b) Hopping (locator / strong-disorder) expansion in the interaction picture w.r.t. the diagonal V.
    The amplitude of an n-hop path is an integral over the time simplex of exp(-i sum_x v_x tau_x),
    tau_x = total time spent on site x; the forward–backward pair averages EXACTLY to
    prod_x phi((tau_x^+ - tau_x^-)), phi(s) = sin(W s/2)/(W s/2) the characteristic function of the
    on-site distribution. So the averaged channel has an exact "local-time influence functional"
    representation. The n-hop remainder is bounded by (4t)^n/n! per amplitude, uniformly in W.
    Compute the low orders exactly/numerically to high precision (order 2: R = 0 escape; then 4, 6 …),
    give the certified enclosure, and determine how the *actual* terms (not the worst-case bound) scale
    with W: is the hopping expansion effectively an expansion in 1/W for t-independent quantities?
    Where does it break (resonances => terms ~ 1/W not 1/W^2)?

(c) Resummation beyond the radius of rigorous control: Padé / Borel-type / conformal-map resummation of
    the series in t; compare against the reference and state clearly that this is heuristic. Is there
    any way to get a bound from the resummed series (e.g. Stieltjes/positivity structure of
    P_in(t) for R = 0, moment-problem bounds)?

Headline deliverable: the "rigorous short-time window" t*(W, eps, order) for both expansions, and an
honest statement of how expensive it is to extend it.
