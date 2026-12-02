import sales_report
import read_sales
import read_sales2


def main():
    while True:
        print('\nSALES REPORTING SYSTEM')
        print('1. Show all sales (while loop)')
        print('2. Show all sales (for loop)')
        print('3. Calculate total sales')
        print('4. Exit')
        choice = input('Choose an option (1-4): ')
        if choice == '1':
            read_sales.main()
        elif choice == '2':
            read_sales2.main()
        elif choice == '3':
            sales_report.main()
        elif choice == '4':
            print('Goodbye!')
            break
        else:
            print('Please choose a number from 1 to 4.')


if __name__ == '__main__':
    main()
