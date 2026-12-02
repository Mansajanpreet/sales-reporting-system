# Read the amounts in sales.txt using a for loop.

def main():
    try:
        with open('sales.txt', 'r') as sales_file:
            for line in sales_file:
                amount = float(line)
                print(f'{amount:,.2f}')
    except FileNotFoundError:
        print('sales.txt was not found.')
    except ValueError:
        print('Non-numeric data found in sales.txt.')


if __name__ == '__main__':
    main()
