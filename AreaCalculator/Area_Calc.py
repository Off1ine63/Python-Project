print("------Area Calculator 📐------")



print("Choose shape (1-4) or press 5 to quit \n1) Triangle \n2) Rectangle \n3) Square \n4) Circle")
shape = int(input("Choose:"))

if shape == 1:
    height  =  float(input("Enter height:"))
    base = float(input("Enter base:"))
    print("Area of triangle:", (height*base)/2)
elif shape == 2:
    length = float(input("Enter length:"))
    width = float(input("Enter width:"))
    print("Area of rectangle:",length*width)
elif shape == 3:
    side = float(input("Enter side:"))
    print("Area of square:", side*side)
elif shape == 4:
    radius = float(input("Enter radius:"))
    print("Area of circle:", 3.14* (radius**2))
else:
    quit()


