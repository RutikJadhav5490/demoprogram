#Hashtags are comments.
#It won't run.

#Here are variables.
first_name = str(input("What is your name?: ")) #Note: This is a string (str). Strings are surrounded by quotes.
if {first_name} == "":
    print("No name was given.")

    sport = str(input("What sport do you play?: "))
    if {sport} == "":
        print("No sport was given.")

age = int(input("What is your age?: "))

#Float GPA
gpa = float(input("And your GPA? (Grade Point Average): "))

print(f"Hello {first_name}! You like {sport}, have a GPA of {gpa}, and you are {age}.")

#Calculates GPA
gpa_result = gpa - 1.5
if gpa_result >= 0.0:
    allowed_to_play = True
else:
    allowed_to_play = False
print(f"{first_name} allowed to play {sport}?: {allowed_to_play}")

#if statements :D
if allowed_to_play:
    print(f"{first_name} can play {sport}, How lovely!")
else:
    print(f"{first_name} cannot play {sport}. Bummer.")

print_triangle = True
if print_triangle: True
print("        *")
print("       * *")
print("      *   *")
print("     *     *")
print("    *********")
print_square = True
if print_square: True
print("    *********")
print("    *       *")
print("    *       *")
print("    *       *")
print("    *********")
print_circle = True
if print_circle: True
print("       ***")
print("    *       *")
print("   *         *")
print("   *         *")
print("    *       *")
print("       ***")