# Name: Vishal Nayak
# ERP ID / Identifier: RU-25-11610
# Unit: 2
# Question Number: 2.3 - Fault-Tolerant Scientific Calculator & Logger

import math


class NegativeSqrtError(Exception):
    """Raised when the user requests a square root of a negative number."""


def calculate(choice, a, b=None):
    if choice == '1':
        return a + b, f'{a} + {b}'
    if choice == '2':
        return a - b, f'{a} - {b}'
    if choice == '3':
        return a * b, f'{a} × {b}'
    if choice == '4':
        return a / b, f'{a} ÷ {b}'
    if choice == '5':
        return math.pow(a, b), f'{a} ^ {b}'
    if choice == '6':
        if a < 0:
            raise NegativeSqrtError('Square root of a negative number is not supported.')
        return math.sqrt(a), f'sqrt({a})'
    if choice == '7':
        if a <= 0:
            raise ValueError('Logarithm input must be greater than zero.')
        return math.log(a), f'ln({a})'
    if choice == '8':
        return math.sin(math.radians(a)), f'sin({a} degrees)'
    if choice == '9':
        return math.cos(math.radians(a)), f'cos({a} degrees)'
    if choice == '10':
        return math.tan(math.radians(a)), f'tan({a} degrees)'
    raise ValueError('Invalid operation selected.')


def main():
    history = []
    while True:
        print('\n=== SCIENTIFIC CALCULATOR ===')
        print('1.Add  2.Subtract  3.Multiply  4.Divide  5.Power')
        print('6.Square root  7.Natural logarithm  8.Sin  9.Cos  10.Tan')
        print('11.Show history  0.Exit')
        choice = input('Choose operation: ').strip()
        if choice == '0':
            print('Calculator closed.')
            break
        if choice == '11':
            print('Valid calculation history:')
            for entry in history:
                print(entry)
            continue

        try:
            if choice in {'1', '2', '3', '4', '5'}:
                first = float(input('Enter first number: '))
                second = float(input('Enter second number: '))
                result, expression = calculate(choice, first, second)
            elif choice in {'6', '7', '8', '9', '10'}:
                first = float(input('Enter number: '))
                result, expression = calculate(choice, first)
            else:
                raise ValueError('Please choose a listed operation.')
        except ZeroDivisionError:
            print('Error: division by zero is not allowed.')
        except NegativeSqrtError as error:
            print('Custom error:', error)
        except ValueError as error:
            print('Input/operation error:', error)
        except OverflowError:
            print('Error: result is too large to calculate.')
        else:
            print(f'Result: {result:.10g}')
            history.append(f'{expression} = {result:.10g}')
            print('Calculation saved to history.')
        finally:
            print('Audit status: operation attempt completed.')


if __name__ == '__main__':
    main()
