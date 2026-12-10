'''used matplotlib.org to get code to customise graphs'''
import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import measurements
fontSize=14
plt.rcParams.update({'font.size': fontSize})
M=500 #change to lower value if taking too long to run
L=50
a=1.2
p=[0.5,0.52,0.54,0.56,0.58] 
allarea=np.array([])
for j in range(len(p)): # loop for different values of p
    for i in range(M):
        z=np.random.rand(L,L)
        m=z<p[j]
        lw,num = measurements.label(m)
        labelList = np.arange(lw.max()+1)
        area = measurements.sum(m,lw,labelList)
        allarea=np.append(allarea,area)
    n,sbins =np.histogram(allarea,bins=int(max(allarea)))
    s=0.5*(sbins[1:]+sbins[:-1])
    logamax = np.ceil(np.log(max(s))/np.log(a))
    logbins = a**np.arange(0,logamax)
    nl, nlbins = np.histogram(allarea,bins=logbins)
    ds=np.diff(logbins)
    sl=0.5*(logbins[1:]+logbins[:-1])
    nsl =nl/(M*L**2*ds)
    v = nsl>0 
    log_sl = np.log10(sl[v])
    log_nsl = np.log10(nsl[v])
    plt.plot(log_sl,log_nsl, label= 'p='+ str(p[j]))
plt.xlabel('$log_{10}s$')
plt.ylabel('$log_{10}n(s,p)$')
plt.legend(loc='best')
plt.show()
