# Read the amounts in sales.txt using a while loop.

def main():
    try:
        with open('sales.txt', 'r') as sales_file:
            line = sales_file.readline()
            while line != '':
                amount = float(line)
                print(f'{amount:,.2f}')
                line = sales_file.readline()
    except FileNotFoundError:
        print('sales.txt was not found.')
    except ValueError:
        print('Non-numeric data found in sales.txt.')


if __name__ == '__main__':
    main()
