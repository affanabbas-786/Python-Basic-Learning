# I wake up
# If I'm hungry
#     I eat breakfast
#
# I leave my house
# if it's cloudy
#     I bring an unbrella
# otherwise
#     I bring sunglasses
#
# I'm at a resaurant
# if I want meat
#     I order a steak
# otherwise if I want pasta
#     I order spaghetti & meatballs
# otherwise
#     I order a salad.

is_male = True
is_Tall = True

if is_male and is_Tall:
    print("You are a tall or both")
elif is_male and not(is_Tall):
    print("You are a short male")
elif not(is_male) and is_Tall:
    print("You are not a male but Tall ")
else:
    print("You are not a male and not tall")



# if is_male or is_Tall:
#     print("You are a tall or male or both")
# else:
#     print("You are neither male nor tall")

