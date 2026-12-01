# Created by Lyka Ada Rhodes, as part of research project with Prifysgol Caerdydd/Cardiff Unvirestiy 29/11/2026. 
# (No AI used to write code, however was used to explain documentation)
# Based on DCS developed by Schwarz et al (2024)
# Schwarz, S., Bieg, T., Svecnik, E., Schmölz, A., Geppert, C., & Gerdenitsch, C. (2024). Digital Competence Scale (DCS). Nordic Journal of Digital Literacy, 19(3), 126–143. https://doi.org/10.18261/njdl.19.3.2 

# Import modules to help
import numpy as np # Used to generate random values
import csv
from datetime import datetime

# Function for generating random number, seed is fixed for replication (1883 for the founding of Cardiff University)
rng = np.random.default_rng(seed=1883)




# In this section we deffine constants for the experiment, these are all aquired from Schawaz et al (2024)

# Number of times the experiencent is repeated and the number of particiaants each experiment has 
epochs = 1000000
number_of_participants = 132 

# Calculated from approx value on Schawarz et al 2024 Figure 1
mean_individaul_score = 5.32 
first_quartile_individual = 4.68
third_quartile_individual = 6.00

mean_total_score = mean_individaul_score * 12 # Appox 63.84
first_quartile_total = first_quartile_individual * 12 # Appox 56.16
third_quartile_total = third_quartile_individual * 12 # Aprox 72

# Calcuated from Schawarz et al 2024 et al 2024, Table 3
# Calculated by summing all SD for each question dividing by number of questions 12
mean_sd = (1.23 + 1.06 + 1.20+  1.16+  0.97+  1.53 + 1.64 + 1.38+  1.13 + 1.50 + 1.29  + 1.39 ) /12 # SD 1.29
total_mean_sd = mean_sd * 12





# Helper function, to generate random round integers within a set range.
def number_generator(mean, sd):

    # Min & Max range based of the range of possible scroes from Schwarz et al (2024)
    min_score, max_score = 12, 84
    
    # This while loop, insure that only values with in the acceptible are returned
    while True: 
        
        # Generate the random integere, given a set mean and standard deviation
        output = round(rng.normal(loc=mean, scale=sd))
        
        # if the values is equal to/greater than the mininiumu score AND is equal to/less than the max possible score…
        # we can return the output thus breaking the look
        if output >= min_score and output <= max_score: return output
        





# Stores the full RESults of the experiment, and the total number of scores above & below that can be used for the extreme group experiment
full_res = []
total_scores_above = 0
total_scores_bellow = 0


# Runs the experiment, the desired amount of times.
for epoch in range(epochs):
    print(epoch) # Display the number of epoch, to monitor if the program is functioning
    
    # Stores this specific experiments, scores, above scores and bellow scores
    exp_scores = []
    exp_scores_above, exp_scores_bellow = 0, 0
    
    
    # Calculates each individual particiapant scores
    for particiapnt in range(number_of_participants):
        
        # Mean and Standard deviation taken from Schwarz et al. (2024)
        score = number_generator(mean=mean_total_score, sd=total_mean_sd)
        
        # if the scores is bellow the first quartile, we can increase the counter for this experiment and the global total
        if score < first_quartile_total: 
            total_scores_bellow = total_scores_bellow + 1
            exp_scores_bellow = exp_scores_bellow + 1
            
        # if the scores is above the third quartile, we can increase the counter for this experiment and the global total
        if score > third_quartile_total: 
            total_scores_above = total_scores_above + 1
            exp_scores_above = exp_scores_above + 1 
        
        # Regardless of range, save it to total scores. 
        exp_scores.append(score)
        
    # Calculate the mean score for this experiment
    mean_scores = sum(exp_scores) / number_of_participants 
    
    # The number of ussable scores is the sum of particpants who score bellow the 1st quartile OR abover the 3rd.
    ussable_scores = exp_scores_bellow+exp_scores_above
    
    # Save this experiments results to the full results table.
    full_res.append((mean_scores, exp_scores_bellow, exp_scores_above, ussable_scores, ussable_scores / number_of_participants ))
        

# This function saves the full results to a csv file of the name YY/mm/dd_Simulation_results.
# The header is labeld
output_file = datetime.now().strftime('%Y-%m-%d') + "_Simulation_Results.csv"
with open(output_file, "w", newline="", encoding="utf-8") as file:
    file.write("Mean_Score,Scores_Under,Scores_Over,Ussable_Scores,Percentage_of_Usable\n") # Saves the header
    csv.writer(file).writerows(full_res)   # saves the results




# Now we want to seperate out the desired columns from our ussable results
mean_scores = []
usable_scores = []
percentage_of_usable_scores = []

for res in full_res: # Gets each individual results
    mean_score, scores_bellow, scores_above, ussable_score, percentage_of_usable_score = res
    
    # appends the individaul scores to the seperate list
    mean_scores.append(mean_score)
    usable_scores.append(ussable_score)
    percentage_of_usable_scores.append(percentage_of_usable_score)
    


# Calculate desire total values
tot_mean_score = sum(mean_scores) / epochs # Mean of all the mean scores
tot_mean_number_ussable_score = sum(usable_scores) / epochs # Mean Number of total ussable 
tot_ussable_score = sum(usable_scores) # The total number of ussable scores
tot_percentage_of_usable = sum(percentage_of_usable_scores)/ epochs # The percentage of ussable scores 
tot_participants = epochs * number_of_participants # Total number of participants


# Print Desired results
print("Total Mean Scores: ", tot_mean_score)
print("Total Mean number of usable Scroers: ", tot_mean_number_ussable_score)
print("Total Ussable Scores: ", tot_ussable_score, "/", tot_participants) 
print("Total Percentage of usable scores vs total scores: ", tot_percentage_of_usable)

