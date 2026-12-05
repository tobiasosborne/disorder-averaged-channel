"""Positive quadrature for the energy density of the half-line Abel mean."""
import numpy as np
from scipy.special import ndtr, voigt_profile

def density(h, eta, d, n, E=0.):
    # State a=h^2 Re(m), y=log(1+h^2 Im(m)/eta). Same real tangent chart at zero.
    A = np.arcsinh(1/(2*eta)) if eta else 32.
    Y = np.logaddexp(0.,2*np.log(h/eta)) if eta else 64.
    na, ny = 2*int(np.ceil(n*A))+1, int(np.ceil(n*Y))+1
    ag = h*h*np.sinh(np.linspace(-A,A,na))
    yg = np.linspace(0,Y,ny)
    b = np.expm1(yg)
    # Integrate x=v-E-a on signed exponential bins, with exact Gaussian masses.
    scale = eta if eta else .00001
    cutoff = abs(E)+ag[-1]+12
    size = int(np.ceil(3*n*np.arcsinh(cutoff/scale)))
    # At zero width omit x=0 as a representative. Its infinite norm and
    # infinite real shift have no finite Riccati image. Split that bin at zero.
    nodes = np.linspace(-np.arcsinh(cutoff / scale), np.arcsinh(cutoff / scale),
                        2 * size + (1 if eta else 2))
    xg = scale * np.sinh(nodes)
    edges = (xg[1:] + xg[:-1]) / 2
    arg = edges[None,:]+ag[:,None]+E
    cdf = ndtr(arg)
    tail = ndtr(-arg)
    w = np.column_stack((cdf[:,0],np.where(arg[:,:-1]>0,tail[:,:-1]-tail[:,1:],np.diff(cdf)),tail[:,-1]))
    if eta == 0:
        from scipy.sparse import csr_matrix
        w[w < 1e-90] = 0.
        wx = csr_matrix(w.T)
    xx = xg[None,:]
    bb = np.exp(yg[:,None])
    den = xx**2+(eta*bb)**2
    with np.errstate(divide='ignore',invalid='ignore'):
        aa = h*h*xx/den
        yy = np.log1p(h*h*bb/den)
    aa = np.nan_to_num(aa,nan=0.)
    ai = np.clip((np.arcsinh(aa/h**2)+A)*(na-1)/(2*A),0,na-1)
    yi = np.clip(yy*(ny-1)/Y,0,ny-1)
    ia = np.minimum(ai.astype(int),na-2)
    iy = np.minimum(yi.astype(int),ny-2)
    da, dy = ai-ia, yi-iy
    index = (iy*na+ia).ravel()
    shapes = [(sy*na+sx, ((dy if sy else 1-dy)*(da if sx else 1-da)).ravel())
              for sy in range(2) for sx in range(2)]
    def step(mu):
        if eta == 0:
            mu[mu < 1e-90] = 0.
            p = (wx @ mu.T).T.ravel()
        else:
            p = (mu@w).ravel()
        return sum(np.bincount(index+off, weights=p*c, minlength=na*ny)
                   for off,c in shapes).reshape(ny,na)
    mu = np.zeros((ny,na))
    mu[0,na//2] = 1.
    for j in range(500):
        mu1 = step(mu)
        if abs(mu1-mu).sum()<2e-14:
            break
        mu = mu1
    else:
        raise RuntimeError("lead iteration")
    killed = mu.copy()
    for _ in range(d-1):
        killed = step(killed*(-np.expm1(-yg[:,None])))
    if eta == 0:
        lead_ratio = b[:,None]/(1+b[:,None]+b[None,:])
        endpoint = np.exp(-(E+ag[:,None]+ag[None,:])**2/2)/np.sqrt(2*np.pi)
        return np.sum(killed*((lead_ratio @ mu) @ endpoint))
    # Bilinear terminal. Discard negligible atoms only for this floating check.
    l,k = np.where(mu>1e-18)
    a0,b0,m0 = ag[k], b[l], mu[l,k]
    ans = 0.
    for j,i in zip(*np.where(killed > killed.sum()*1e-18)):
        widths = 1+b[j]+b0
        ans += killed[j,i]*np.dot(m0,(b[j]/widths)*voigt_profile(E+ag[i]+a0,1.,eta*widths))
    return ans

