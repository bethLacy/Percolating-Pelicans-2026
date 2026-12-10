'''used matplotlib.org to get code to customise graphs'''
import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import measurements
fontSize=14
plt.rcParams.update({'font.size': fontSize})
M=50 #change to lower value if taking too long to run
L=[5,100] #change values in here
a=[1.2,5] #change values in here
p=[0.5,0.52,0.54,0.56,0.58] 
allarea=np.array([])
fig,axs = plt.subplots(2,2)
for k in range(2):
    for l in range(2): #loop for L
        for j in range(len(p)): # loop for different values of p
            for i in range(M):
                z=np.random.rand(L[l],L[l])
                m=z<p[j]
                lw,num = measurements.label(m)
                labelList = np.arange(lw.max()+1)
                area = measurements.sum(m,lw,labelList)
                allarea=np.append(allarea,area)
            n,sbins =np.histogram(allarea,bins=int(max(allarea)))
            s=0.5*(sbins[1:]+sbins[:-1])
            logamax = np.ceil(np.log(max(s))/np.log(a[k]))
            logbins = a[k]**np.arange(0,logamax)
            nl, nlbins = np.histogram(allarea,bins=logbins)
            ds=np.diff(logbins)
            sl=0.5*(logbins[1:]+logbins[:-1])
            nsl =nl/(M*L[l]**2*ds)
            v = nsl>0 
            log_sl = np.log10(sl[v])
            log_nsl = np.log10(nsl[v])
            axs[k,l].plot(log_sl,log_nsl, label= 'p='+ str(p[j]))
axs[0,0].set_title('plot where L = '+ str(L[0])+ ' and a = '+ str(a[0]))
axs[0,1].set_title('plot where L = '+ str(L[1])+ ' and a = '+ str(a[0])) 
axs[1,0].set_title('plot where L = '+ str(L[0])+ ' and a = '+ str(a[1])) 
axs[1,1].set_title('plot where L = '+ str(L[1])+ ' and a = '+ str(a[1])) 
axs[0,0].legend(loc='best')
axs[0,1].legend(loc='best')
axs[1,0].legend(loc='best')
axs[1,1].legend(loc='best')
axs[0,0].set_xlabel('$log_{10}s$')
axs[0,0].set_ylabel('$log_{10}n(s,p)$')
axs[1,0].set_xlabel('$log_{10}s$')
axs[1,0].set_ylabel('$log_{10}n(s,p)$')
axs[0,1].set_xlabel('$log_{10}s$')
axs[0,1].set_ylabel('$log_{10}n(s,p)$')
axs[1,1].set_xlabel('$log_{10}s$')
axs[1,1].set_ylabel('$log_{10}n(s,p)$')
plt.show()
