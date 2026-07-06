# In this program we're going to Find the area of Circle.
# Here is formula is PI value * Radius ** 2
# To calculate Area of Circle we need Radius of Circle
Radius = float(input("Enter The Radius of the cirlce :-"))

# Now we take pi value by math module
import math

#Here we calculate area of circle by formula & store in an variable
Area = math.pi * Radius ** 2

# Here we print the Area of Circle 
print(f"The area of circle is:-{Area}")

