# student number:

def do_arithmetic(x, y, op):
    if op == 'add':
        z = x+y
        return z
    if op == 'multiply':
        z = x*y
        return z
    if op == 'subtract':
        z = x-y
        return z
    if op == 'divide':
        z = x/y
        return z
    
    do_arithmetic(10, 4, 'add')
    #do_arithmetic(10, 4, 'subtract')
    do_arithmetic(2, 3, 'multiply')
    #do_arithmetic(10, 4, 'divide')

def sum_of_digits(s):
    sum = 0
    for digit in str(s):
        sum+=int(digit)
    return sum    



### --- IMPORTANT: DO NOT REMOVE OR CHANGE THE CODE BELOW ---
if __name__ == '__main__':
    testcases = {'do_arithmetic': [(10, 4, 'add'), (2, 3, 'multiply')],
    'sum_of_digits':[("123",), ("10a20",)]}

    print('\n-- do_arithmetic testcases --')
    for args in testcases['do_arithmetic']:
        print('input:', str(args))
        print('output:', do_arithmetic(*args))
        print('-----------')

    print('\n-- sum_of_digits testcases --')
    for args in testcases['sum_of_digits']:
        print('input:', str(args))
        print('output:', sum_of_digits(*args))
        print('-----------')
