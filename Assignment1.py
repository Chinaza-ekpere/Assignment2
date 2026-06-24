#multiplication table and pattern generator

def multiplication_table(n):
     for base_number in (2, n+1):
        print('_'*30)
        print(f'{base_number}  multiplication:')
        print('_'*30)

        for multiplier in range(1, n+1):
            result = base_number * multiplier
            print(f'{base_number} x {multiplier} = {result}')

multiplication_table(10)
multiplication_table(15)

def pattern(n):
    rows = 5
    # for row in range(rows):
    #     for space in range(rows - row):
    #         print(' ',end=' ')
    #     for column in range(row * 2 + 1):
    #         print(n , end= ' ')
    #     print()

    for row in range(rows):
        for column in range(rows):
            print(n, end=" ")
        print()
    print()


print()
pattern(10)
pattern(15)