#For some reason on my (Molly) laptop I need to import the following line to run the code on my laptop each time
#Leave this here, just for my quick access, you shouldn't have any issues running
# py -3.14 -m pip install numpy matplotlib scipy

import numpy as np
import matplotlib.pyplot as plt

#Writing a simulation to find the density of a spanning cluster Task 6

#Setting up a 4x4 test array below, similar to in the book Fig 1.2
#p= 0.5 #probability of a site being occupied
#z= np.random.rand(4,4) #generating a 4x4 array of random numbers between 0 and 1
#m= z<p 

#Test image of the 4x4 array
#plt.imshow(m, cmap='gray')
#plt.show()

#importing the relevant builtin functions to find clusters
#measurements deprecated, updated version to use ndimage instead as in task 2
from scipy import ndimage 
#lw, num = ndimage.label(m) #which cluster as site belongs to, number of clusters

#This section is inspired by code from page 11 from the book, with suitable adjustments to suit our needs
#SpanningClusterDensity will return the probability that a site belongs to a spanning cluster
#Given a probability p and a lattice size L


def spanningClusterDensity(p, L):
    N= 1000 #number of simulations
    Ni= 0 #number of simulations with a spanning cluster
    i= 0
    for i in range(N):
        z = np.random.rand(L,L) #generate a LxL array of random numbers between 0 and 1
        m = z < p #array saying which sites are occupied or not, based on threshold prob
        lw, num = ndimage.label(m) #which cluster as site belongs to, number of clusters

        perc_x = np.intersect1d(lw[0,:],lw[-1,:]) #finds the clusters that touch the top and bottom of the lattice
        perc = perc_x[np.where(perc_x>0)] #removes the 0 cluster from the lattice
        perc_y = np.intersect1d(lw[:,0],lw[:,-1]) #finds the clusters that touch the left and right of the lattice
        perc_2= perc_y[np.where(perc_y>0)] #removes the 0 cluster from the lattice    

        if len(perc) > 0:
            Ni= Ni + 1
        elif len(perc_2) > 0: #different from book, we are more thorough here and account for spanning in both directions
            Ni= Ni + 1

        i= i + 1
    return Ni/N #returns the probability that a site belongs to a spanning cluster a.k.a the spanning cluster density

#Testing the density of spanning clusters
result = spanningClusterDensity(0.59, 200)
print(result)