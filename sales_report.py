# Display the total of the amounts in sales_data.txt.

def main():
    total = 0.0
    try:
        with open('sales_data.txt', 'r') as infile:
            for line in infile:
                amount = float(line)
                total += amount
        print(f'Total sales: {total:,.2f}')
    except FileNotFoundError:
        print('sales_data.txt was not found.')
    except ValueError:
        print('Non-numeric data found in sales_data.txt.')


if __name__ == '__main__':
    main()
