name= input("Agent please enter your real name;")
gadget= input("You must also enter your favourite gadget;")

agent_number = 8
speed_rating =3.7
mission_count = 12
height= 6
is_active= 4

print(type(name))
print(type(gadget))
print(type(speed_rating))

agent_number_text= str(agent_number)
mission_count = str(mission_count)
speed_rating = str(speed_rating)
height = str(height)
is_active = str(is_active)

print(type(mission_count))
print(type(speed_rating))
print(type(height))
print(type(is_active))
print(type(agent_number_text))

first_three = name[0:3]
last_letter = name[-1]
code_name = first_three + last_letter
print("First three letters of name;", first_three)
print("Last letter of name;", last_letter)
print("Secret code name", code_name)

      
