print('========== PYTHON CALCULATOR ==========')

while True:
    first_number = float(input('Enter 1st num.. '))
    operator = input('Enter operator (*,+,-,/): ')
    second_number = float(input('Enter 2nd num.. '))

    if operator == '*':
        answer = first_number * second_number
    elif operator == '+':
        answer = first_number + second_number
    elif operator == '-':
        answer = first_number - second_number
    elif operator == '/':
        if second_number == 0:
            print('You cannot divide by zero.') 
            continue
        answer = first_number / second_number
    else:
        print('Invalid operator')
        continue

    print('\nEquals to:', answer)

    while True:
        print('\nDo you wish to continue?')
        print('To quit, press x')
        print('\nSelect an operator to continue')

        operator = input('Enter operator (*,+,-,/): ')

        if operator == 'x':
            break

        third_number = float(input('Enter next number.. '))

        if operator == '*':
            answer = answer * third_number
        elif operator == '+':
            answer = answer + third_number
        elif operator == '-':
            answer = answer - third_number
        elif operator == '/':
            if third_number == 0:
                print('You cannot divide by zero.') 
                continue
            answer = answer / third_number
        else:
            print('Invalid operator')
            continue

        print('Equals to:', answer)
        
    break

input('Press Enter to close...')