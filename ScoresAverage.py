math = float(input('Enter your math score: '))
algorithm = float(input('Enter your algorithm score: '))
physics = float(input('Enter your physics score: '))

avg = (math + algorithm + physics) / 3

print(f'Your average score is: {avg:.2f}')