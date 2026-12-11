# README

## Folder structure

There are 4 main folders withing this repo:
- '.venv' contains the required files to set up the local environment
- '1D Model (Task 2)' contains one file with all the code for Task 2
- '2D Model (Task 4,5)' contains two files with code for Tasks 4 and 5
- 'Spanning Cluster Density (Task 6,7)' contains one file with code for Tasks 6 and 7

## Required installations

The folder .venv contains a python environment which has been configured to include the required libraries without the need for local installations.
This environment uses python 3.14.2, so this will need to be installed on your device, and you may need to try changing your python interpreter if you run into problems.
The codes here have been able to run on all of our devices locally with slightly different installations, so if there are issues it will likely be device specific rather than an issue with our coding.

## Troubleshooting

If you run into issues with library installations, it may be wise to try switching the interpreter to your own python installation (3.14+) and installing libraries locally (using "pip install numpy matplotlib scipy").

If code seems to be taking a long time to run this is likely by design due to high iteration counts, give it a few minutes and it should run successfully.

## File 1: '1D Model (Task 2).py'

This script is used for our investigation for task 2 (section 2 of the report).

It simulates cluster number density in one dimension and compares the simulated results against the theoretical expectation.
It also then computes the characteristic and average cluster size, both based on theory and simulations.
It repeats this experiment for various values of p, creating a figure of results for the c.n.d. for each. 
Using the results for cluster size, it creates two figures to show how they change with p, both in simulation and in theory.
Finally, it uses the cluster size results to estimate the corresponding exponents using our simulated results, then compares these against the theoretical expectations.

The results are explained in more depth in our report, and the process is explained by the comments directly in the code.

## File 2: '2D Model (Task 4).py'

This script is used for our investigation for task 4 of the report (section 4 of the report).

This script is used to plot the cluster number density against the size of the cluster for different values of L and a to show the affects each of these have on the plots on a 2 dimensional model, where we chose our values of L = {5,100}, a ={1.2,5}, where we chose a logarithmic graph for readability of results, where we vary the value p to show how the graphs change with the given p value. (used matplotlib.org to get code to customise graphs)

## File 3: '2D Model (Task 5).py'

This script is used for our investigation for task 5 of the report (section 4 of the report).

This script plots the cluster number density against the size of the cluster for L=50 and a =1.2 for varying values of p so we can investigste the behaviour of the graph as p approaches it critical value. (used matplotlib.org to get code to customise graphs)

## File 4: 'Tasks_6_7_investigating_spanning_clusters.py'

This script is used for our investigation for tasks 6 and 7 (section 5 of the report).
It calculates the density of the spanning cluster and probability of a spanning cluster across a range of probabilities for different values of L, we investigated L across powers of two (L= 16, 32, 64, 128). 
Expect a runtime of a few minutes as lots of iterations are required for the larger arrays.

The program uses builtin functions from packages like scipy to efficiently check if a 2 dimensional system is percolating and to find the area of any spanning clusters. The function spanningClusterDensity outputs two arguments, the first being P(p,L) and the second being Pi(p,L)

Task 7 investigates how the density of the spanning cluster and the probability of a spanning cluster changes across different L values. You can observe code that lots the relevant graphs

Task 7 also investigates the exact vs simulated values for the density of the spanning cluster and the probability of a spanning cluster, it does so by running the spanningClusterDensity function with a range of small L values

The scaling exponents file focuses on the last part of task 7

