word = 'Hockey'
for number in range(5):
    if number < 5:
        print(word)
    else:
        break

for number in range(11):
    print(number)

for number in range(10, -1, -1):
    print(number)

loop_number = int(input('How many cycles would you like to run?'))
for number in range(loop_number):
    print('Coding rules!')

my_team = 'Predators'
for character in my_team:
    print(character)

for number in range(101):
    if number % 3 == 0 and number % 5 == 0:
        print('3 and 5')
    elif number % 3 == 0:
        print('Only 3')
    elif number % 5 == 0:
        print('Only 5')
    else:
        print('Not 3 or 5')

run_cycle = 0
while run_cycle < 5:
    print('Hello')
    run_cycle += 1

user_password = '123456789'
password_incorrect = True
while password_incorrect == True:
    password_attempt = (input('Password:'))
    if password_attempt == user_password:
        print('User verified')
        password_incorrect = False
    else:
        print('Incorrect password try again.')
