import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n') == '1\n'
    assert solve('4\n') == '2\n'
    assert solve('2\n') == '1\n'
    assert solve('10000000000\n') == '5000000000\n'
    assert solve('9999999999\n') == '4999999999\n'
    assert solve('473\n') == '232\n'
    assert solve('9999999967\n') == '1\n'
    assert solve('9998200081\n') == '4999050046\n'
    assert solve('6969696\n') == '3484848\n'
    assert solve('3000000021\n') == '1500000010\n'
    print('OK')

if __name__ == '__main__':
    main()
