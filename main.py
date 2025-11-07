# Define a function to find a cube and define another function which let 
# execute the cube function if the number is divisible by 3

def cube(x):
    if x%3 == 0:
        ans= x**3
        return ans


num = int(input("Enter a number: ")) 
print(cube(num))

