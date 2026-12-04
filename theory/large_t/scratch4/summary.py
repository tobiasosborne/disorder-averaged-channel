from mpmath import iv
iv.dps=35;I=iv.mpf;s=I(6)/7;mu=I('2.693851');c=2**(-s/2)*iv.gamma((1-s)/2)/iv.sqrt(iv.pi);r=2+21*iv.sqrt(2/iv.pi);b=(r+iv.sqrt(r*r+4))/2
print('required lambda at 8,6,4,benchmark',*[float((I(t)**s/(mu*c)).a) for t in (8,6,4,'2.309')]);print('21 exponent interval',iv.ln(I('2.26')),2*iv.ln(b));print('return lower at 21 from d5',(.7273/81));print('benchmark old band edge',5+12/I('2.309'))
