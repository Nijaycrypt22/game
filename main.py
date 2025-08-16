# ask user to input name
name= input("ENTER YOUR NAME\n")
# welcome user to the game game with their name
print(f"Welcome Chef{name}")
# ask user to enter a budget betwen 100 to 1000
budget =float(input("enter a budget between $100 to $1000"))
# ask users to enter a random number from 1-4
number = int(input("enter a number from 1-4"))
cake = 1
springroll = 2
samosa = 3
bread = 4
# assign each number to a pastry either cake, springroll,samosa and bread 
# mention available ingredients and define its cost
flour = 100
eggs =80 
butter= 50
sugar=200
minced_meat = 400
flaked_fish= 300
milk =150
vegetables =150
vanilla_essense = 200
yeast = 100
baking_soda =100
nutmeg =50
salt = 50
# define the price to bake each pastry and print appropraite responce for games
bake_cake =sum([flour,eggs,milk,butter,sugar,baking_soda])
if number ==1 and budget>=bake_cake:
    print(f"Congratulations Chef {name}, you just baked the worlds best cake")
bake_springroll= sum([flour,sugar,salt,vegetables,minced_meat,nutmeg])
elif number==2 and budget>= bake_springroll
     print(f"Way to go chef{name}, that springroll is yummy")