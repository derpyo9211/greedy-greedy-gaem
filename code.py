print("Funny greed game")
print("======================================")
route = input('take sword?')
if route == 'yes':
    print("you've obtained the sword of freewill")
    choice = input('travel to castle or commit seppuku? "(caste 1 seppuku 2)"')
    if choice == ('1'):
        print('you make your way to the castle, this is where the treasure is held')
        decide = input('the king stops you, will you kill him to get the treasure or let him cut you down. 1 to kill 2 to not')
        if decide == ('1'):
         print('you kill the king. the treasure is infront of you. but theres still one more thing to. ')
         fate = input('take treasure =1= pray for forgiveness =2=')
         if fate == '1':
          print('you get the treasure worth a million dollars. but a million people perish from a curse')
         elif fate == '2':
          print('god answers your prayers and smites you. you die like a loser')
    elif choice == ('2'):
        print('you die')
elif route == ('no'):
    print("the sword grows legs and lowkey pieces you")
else:
    print('you dont get a choice and die')
