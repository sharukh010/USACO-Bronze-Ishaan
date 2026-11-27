input_file = "Lecture-32/lostcow.in"
output_file = "Lecture-32/lostcow.out"

x = None 
y = None 

def isBetween(y,current,next,direction): 
    if direction == -1: 
        if y<=current and y>= next: 
            return True 
    else: 
        if y>=current and y<=next: 
            return True 
    return False 
def get_distance(x: int , y: int )-> int: 
    direction = 1 
    distance = 1
    next_location = None 
    current_location = x 
    distance_covered = 0 
    while True:
        next_location = x + (direction * distance)
        d = abs(next_location-current_location)
        if isBetween(y,current_location,next_location,direction): 
            distance_covered += min(d,abs(current_location-y))
            # we reach y 
            return distance_covered
        else: 
            distance_covered += d 

        direction = direction * -1 
        distance = distance * 2 
        current_location = next_location

with open(input_file,"r") as file: 
    contents = file.readline()
    x,y = map(int,contents.split())

result = get_distance(x,y)
with open(output_file,"w") as file: 
    print(result,file=file)