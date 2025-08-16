#  ask user to input name
name= input("ENTER YOUR NAME\n")
# welcome user to the game game with their name
print(f"Welcome Chef {name}\n")
# ask user to enter a budget betwen 100 to 1000
budget =float(input("enter a budget between $100 to $1000\n"))
# ask users to enter a random number from 1-4
number = int(input("enter a number from 1-4\n"))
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
bake_springroll= sum([flour,sugar,salt,vegetables,minced_meat,nutmeg])
bake_samosa= sum([flour,sugar,salt, flaked_fish, vegetables,nutmeg])
bake_bread = sum([flour,yeast, baking_soda,sugar,butter,milk])
if number ==1 and budget>=bake_cake:
    print(f"Congratulations Chef {name}, you just baked the worlds best cake")
elif number ==2 and budget>= bake_springroll:
    print(f"Way to go chef {name}, that springroll is yummy")
elif number==3 and budget>= bake_samosa:
    print(f"Amazing taste Chef  {name} this samosa is phenomenal")
elif number==4 and budget>= bake_bread:
    print(f"Quite the baker huh! Chef {name}. Bread so TASTY!!")
else:
    if number ==1:
        balance = bake_cake - budget
    elif number==2 :
        balance = bake_springroll - budget
    elif number ==3:
        balance= bake_samosa -budget
    elif number ==4:
        balance= bake_bread - budget
    else:
        balance=0
 
    print(f"Hard luck chef {name}, not too late to go back to cullinary school!")
    if balance>0:
        print(f" you need {balance} more to bake")
