input_file = "Lecture-32/cowsignal.in"
output_file = "Lecture-32/cowsignal.out"
m = None # number of rows 
n = None # number of cols 
k = None # multiplying factor 
logo = [] # list to store logo 
with open(input_file,"r") as file: 
    contents = file.readlines()
    m,n,k = map(int,contents[0].split())
    current_line_number = 1 
    for line in range(current_line_number,current_line_number+m): 
        row = list(contents[line].replace("\n",""))
        logo.append(row.copy())

scaled_logo = [] # k time scaled version of original 
for r in logo: # go over each and every row in original logo
    row = [] # scaled version of the row 
    for c in r: # go over each and every col in original logo row 
        for _ in range(k): # scaling columns  
            row.append(c)
    for _ in range(k): # scalilng rows 
        scaled_logo.append(row.copy())
        # print("".join(row))

with open(output_file,"w") as file: 
    for row in scaled_logo: 
        print("".join(row),file=file)