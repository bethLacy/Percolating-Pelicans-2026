# Code for Task 6 and 7 of the Spanning Cluster Density investigation
# See the readme for more information on the task and the code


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

p= np.linspace(0.4,1.0,200) #range of probability values from 0.4 to 1.0 with 100 points

p_c = 0.59275 
a = 0.80 #vary to find the value of this at which the plot converges

#Defining a function to find the density of spanning clusters Task 6

def spanningClusterDensity(p, L, N):
    i= 0
    Ni= np.zeros(len(p)) #number of simulations with a spanning cluster
    total_area= np.zeros(len(p)) #initialise total area of spanning clusters to 0
    for i in range(N):
        z = np.random.rand(L,L) #generate a LxL array of random numbers between 0 and 1
        for j in range(len(p)):
            prob_threshold= p[j] #threshold probability for the current iteration
            m = z < prob_threshold #array saying which sites are occupied or not, based on threshold prob
            lw, num = ndimage.label(m) #which cluster as site belongs to, number of clusters

            perc_x = np.intersect1d(lw[0,:],lw[-1,:]) #finds the clusters that touch the top and bottom of the lattice
            perc = perc_x[np.where(perc_x>0)] #removes the 0 cluster from the lattice
            perc_y = np.intersect1d(lw[:,0],lw[:,-1]) #finds the clusters that touch the left and right of the lattice
            perc_2= perc_y[np.where(perc_y>0)] #removes the 0 cluster from the lattice    

            if len(perc) > 0:
                Ni[j] = Ni[j] + 1
                area= ndimage.sum(m, lw, perc[0]) #finds the area of the first spanning cluster if multiple
                total_area[j]= total_area[j] + area #adds this area to the total
            elif len(perc_2) > 0: #different from book, we are more thorough here and account for spanning in both directions
                Ni[j] = Ni[j] + 1
                area2= ndimage.sum(m, lw, perc_2[0]) #finds the area of the first spanning cluster if multiple
                total_area[j]= total_area[j] + area2 #adds this area to the total

            i= i + 1

        
    P= total_area/(L*L*N) #density of a spanning cluster P(p,L)
    P_final= P.tolist() #converting P to a list fixes issue of being labelled as an array
    Pi= Ni/N #probability of a spanning cluster Pi(p,L)
    Pi_final= Pi.tolist()
    print(f"P(p, L) = {P}")
    return  [P_final, Pi_final] #returns the density of a spanning cluster

 

###Task 7: Plotting the density/probability of a spanning cluster P(p,L) against p for different L values

#below code reused from task 2
fontSize = 13  #force manually set font size for all figures
plt.rcParams.update({
    'font.size': fontSize,
    'axes.labelsize': fontSize,
    'axes.titlesize': fontSize,
    'xtick.labelsize': fontSize,
    'ytick.labelsize': fontSize,
    'legend.fontsize': fontSize
})
p= np.linspace(0.4,1.0,200) #range of probability values from 0.4 to 1.0 with 200 points
L1= spanningClusterDensity(p, 16, 1000)
L2= spanningClusterDensity(p, 32, 1000)
L3= spanningClusterDensity(p, 64, 1000)
L4= spanningClusterDensity(p, 128, 1000)

LS = [16, 32, 64, 128] #store the different values of L
results = [
    np.array(L1[1]),
    np.array(L2[1]),
    np.array(L3[1]),
    np.array(L4[1])
]
aval = np.linspace(0.7,0.8, 121) #a list of different values of a to test
errors = []

for a in aval:
    xval = [(p-p_c)*L**a for L in LS] #the array of x axis values
    xref = xval[-1]
    yref = results[-1]
    total_error = 0 #initialising values
    total_points = 0

    #L = 128 is the reference curve and we will compare to the other L 
    #to measure the difference
    #and the one with the least difference will be the best a

    for i in range(3):
        x = xval[i]
        y = results[i]

        mask = (x >= xref.min()) & (x <= xref.max()) #focusing on where they overlap

        y_interpolated = np.interp(x[mask], xref, yref)     
        differences = y[mask] - y_interpolated
        total_error += np.sum(differences**2)
        total_points += len(differences)

    mean_error = total_error/total_points
    errors.append(mean_error)

best_a = aval[np.argmin(errors)]

print("BEST A IS", best_a)

plt.plot(aval, errors)
plt.xlabel("Scaling Exponent a")
plt.ylabel("Mean error")
plt.title("Effect of the scaling componenet 1/v on the mean error")
plt.grid(True)
plt.show()




plt.plot((p-p_c)*16**a, L1[0], label='L=16')
plt.plot((p-p_c)*32**a, L2[0], label='L=32')
plt.plot((p-p_c)*64**a, L3[0], label='L=64')
plt.plot((p-p_c)*128**a, L4[0], label='L=128')
plt.xlabel(r'$(p-p_c)L^a$')
plt.ylabel('Density of Spanning Clusters P(p,L)')
plt.legend()
plt.show()  

plt.plot((p-p_c)*16**a, L1[1], label='L=16')
plt.plot((p-p_c)*32**a, label='L=32')            
plt.plot((p-p_c)*64**a, label='L=64')
plt.plot((p-p_c)*128**a, label='L=128')
plt.xlabel(r'$(p-p_c)L^a$')
plt.ylabel(r'Probability of Spanning Cluster $\Pi(p,L)$')
plt.legend()
plt.show()  


#Task 7 continued, investigating exact values for small L
p_exact= np.linspace(0,1.0,50) #just giving a larger range to investigate entire curve, but still same distance between points

#For L=1 Refer to the book page 12 for the formula
PiL1= p_exact #the probability of a spanning cluster is equal to the probability of a site being occupied
PL1= p_exact #the density of a spanning cluster is equal to the probability of a site being occupied

line_L1= spanningClusterDensity(p_exact, 1, 1000) #run the simulation for L=1
plt.plot(p_exact, PiL1, linewidth=4, label='L=1 (Exact)')
plt.plot(p_exact, line_L1[1], 'o', label='L=1 (Simulation)', markersize=4)
plt.xlabel('Probability (p)')   
plt.ylabel(r'Probability of Spanning Cluster $\Pi(p,L)$')
plt.grid(True)
plt.legend()
plt.show()

plt.plot(p_exact, PL1, linewidth=4, label='L=1 (Exact)')
plt.plot(p_exact, line_L1[0], 'o', label='L=1 (Simulation)', markersize=4)
plt.xlabel('Probability (p)')
plt.ylabel('Density of Spanning Clusters P(p,L)')
plt.grid(True)
plt.legend()
plt.show()  

#Formula taken from book page 14
#For L=2 the exact formula for the probability of a spanning cluster is given by:

PiL2= 4*(p_exact**2)*(1-p_exact)**2 + 4*(p_exact**3)*(1-p_exact) + p_exact**4

#also need to compare to our simulation for L=2

line_L2= spanningClusterDensity(p_exact, 2, 1000) #run the simulation for L=2

plt.plot(p_exact, PiL2, linewidth=4, label='L=2 (Exact)')
plt.plot(p_exact, line_L2[1], 'o', label='L=2 (Simulation)', markersize=4)
plt.xlabel('Probability (p)')
plt.ylabel(r'Probability of Spanning Cluster $\Pi(p,L)$')
plt.grid(True)
plt.legend()
plt.show()