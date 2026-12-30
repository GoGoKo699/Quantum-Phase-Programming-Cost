"""Recover the signed channel multiplier from actual phase measurement probabilities."""
import numpy as np
from math import comb

for n in range(1, 12):
    a = np.sqrt([comb(n, k) / 2**n for k in range(n+1)])
    for m in range(1, n+1):
        q = n+m+1
        phi = 2*np.pi*np.arange(q)/q
        theta = .317
        prob = abs(np.exp(1j*np.outer(theta-phi,np.arange(n+1))) @ a)**2/q
        b = np.correlate(a,a,'full')[n:n+m+1]
        w = np.fft.fft(1/np.r_[b,b[-2:0:-1]]).real/(2*m)
        assert abs(abs(w).sum()*b[-1]-1) < 1e-10
        for j in range(-m,m+1):
            offset = np.pi*np.arange(2*m)/m
            value = prob @ np.exp(1j*j*(phi[:,None]+offset-theta)) @ w
            assert abs(value-1) < 1e-9
print('PASS')
