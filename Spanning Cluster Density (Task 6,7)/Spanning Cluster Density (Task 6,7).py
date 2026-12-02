#For some reason on my (Molly) laptop I need to import the following line to run the code on my laptop each time
#Leave this here, just for my quick access, you shouldn't have any issues running
# py -3.14 -m pip install numpy matplotlib scipy scikit-image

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
import skimage
#lw, num = ndimage.label(m) #which cluster as site belongs to, number of clusters

#This section is inspired by code from page 60 (Excersise 4.1) from the book, with suitable adjustments to suit our needs
#SpanningClusterDensity will return the probability that a site belongs to a spanning cluster
#Given a probability p and a lattice size L


#Defining a function to find the density of spanning clusters Task 6, 
#returns the density of a spanning cluster P(p,L) and probability of a spanning cluster Pi(p,L) respectively

def spanningClusterDensity(p, L):
    N= 1000 #number of simulations
    Ni= 0 #number of simulations with a spanning cluster
    total_area= 0 #initialise total area of spanning clusters to 0
    i= 0
    total_area= 0 #initialise total area of spanning clusters to 0
    for i in range(N):
        z = np.random.rand(L,L) #generate a LxL array of random numbers between 0 and 1
        m = z < p #array saying which sites are occupied or not, based on threshold prob
        lw, num = ndimage.label(m) #which cluster as site belongs to, number of clusters
        labelList = np.arange(lw.max() + 1) #creates a list of all the labels in the lattice
        
        area= ndimage.sum(m, lw, index=labelList) #finds the area of each cluster and assigns it a cluster label
        props= skimage.measure.regionprops(lw) #finds the properties of each cluster
        spanning= False

        for prop in props:
            if (prop.bbox[2]-prop.bbox[0] == L or prop.bbox[3]-prop.bbox[1] == L): #checks if the cluster spans the lattice
                spanning= True
                Ni= Ni + 1 
                total_area= total_area + prop.area #adds the area of the spanning cluster to the total
                break   

        i= i + 1

    Pi= Ni/N #probability of a spanning cluster Pi(p,L)    
    P= total_area/(L*L*N) #density of a spanning cluster P(p,L)
    P_final= float(P) #fixes the issue of np.float64 appearing in the answer
    print(f"P(p, L) = {P_final}, Pi(p, L) = {Pi}")
    return  [P_final, Pi] #returns the density of a spanning cluster and probability of a spanning cluster



#Testing the density of spanning clusters
result = spanningClusterDensity(0.59, 4)

