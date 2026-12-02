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

def spanningClusterDensity(L):
    p= np.linspace(0.4,1.0,100) #range of probability values from 0.4 to 1.0 with 100 points
    its = len(p) #number of iterations for the probability values
    N= 1000#number of simulations
    Ni= np.zeros(its) #number of simulations with a spanning cluster
    total_area= np.zeros(its) #initialise total area of spanning clusters to 0
    i= 0
    for i in range(N):
        z = np.random.rand(L,L) #generate a LxL array of random numbers between 0 and 1
        for j in range(its):
            m = z < p[j] #array saying which sites are occupied or not, based on threshold prob
            lw, num = ndimage.label(m) #which cluster as site belongs to, number of clusters
            labelList = np.arange(lw.max() + 1) #creates a list of all the labels in the lattice

            #area= ndimage.sum(m, lw, index=labelList) #finds the area of each cluster and assigns it a cluster label
            props= skimage.measure.regionprops(lw) #finds the properties of each cluster
            spanning= False

            for prop in props:
                if (prop.bbox[2]-prop.bbox[0] == L or prop.bbox[3]-prop.bbox[1] == L): #checks if the cluster spans the lattice
                    spanning= True
                    Ni[j] = Ni[j] + 1 
                    total_area[j] = total_area[j] + prop.area #adds the area of the spanning cluster to the total
                    break   

    print(total_area)    

    Pi= Ni/N #probability of a spanning cluster Pi(p,L)    
    P= total_area/(L*L*N) #density of a spanning cluster P(p,L)
    P_final= P.tolist() #converting P to a list fixes issue of being labelled as an array
    Pi_final= Pi.tolist() 
    return [P_final, Pi_final] #returns the density of a spanning cluster and probability of a spanning cluster


#Task 7: Plotting the density/probability of a spanning cluster P(p,L) against p for different L values

#below code reused from task 2
fontSize = 17 #force manually set font size for all figures
plt.rcParams.update({
    'font.size': fontSize,
    'axes.labelsize': fontSize,
    'axes.titlesize': fontSize,
    'xtick.labelsize': fontSize,
    'ytick.labelsize': fontSize,
    'legend.fontsize': fontSize
})

p= np.linspace(0.4,1.0,100) #range of probability values from 0.4 to 1.0 with 100 points
L1= spanningClusterDensity(4) 
L2= spanningClusterDensity(8)
L3= spanningClusterDensity(16)
L4= spanningClusterDensity(32)

plt.plot(p, L1[0], label='L=4')
plt.plot(p, L2[0], label='L=8')
plt.plot(p, L3[0], label='L=16')
plt.plot(p, L4[0], label='L=32')
plt.xlabel('p')
plt.ylabel('P(p,L)')
plt.legend()
plt.show()  

plt.plot(p, L1[1], label='L=4')
plt.plot(p, L2[1], label='L=8')            
plt.plot(p, L3[1], label='L=16')
plt.plot(p, L4[1], label='L=32')
plt.xlabel('p')
plt.ylabel('Pi(p,L)')
plt.legend()
plt.show()  

###need to up the iterations for smoother curves
#unfinished