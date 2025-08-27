import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('375 4\n') == '30000\n'
    assert solve('10000 1\n') == '10000\n'
    assert solve('38101 0\n') == '38101\n'
    assert solve('123456789 8\n') == '12345678900000000\n'
    assert solve('1 0\n') == '1\n'
    assert solve('2 0\n') == '2\n'
    assert solve('100 0\n') == '100\n'
    assert solve('1000000000 0\n') == '1000000000\n'
    assert solve('160 2\n') == '800\n'
    assert solve('3 0\n') == '3\n'
    assert solve('10 0\n') == '10\n'
    assert solve('1 1\n') == '10\n'
    assert solve('2 1\n') == '10\n'
    assert solve('3 1\n') == '30\n'
    assert solve('4 1\n') == '20\n'
    assert solve('5 1\n') == '10\n'
    assert solve('6 1\n') == '30\n'
    assert solve('7 1\n') == '70\n'
    assert solve('8 1\n') == '40\n'
    assert solve('9 1\n') == '90\n'
    print('OK')

if __name__ == '__main__':
    main()
