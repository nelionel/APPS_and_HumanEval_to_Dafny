import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('0 5\n') == '5\n'
    assert solve('1 11\n') == '1100\n'
    assert solve('2 85\n') == '850000\n'
    assert solve('0 8\n') == '8\n'
    assert solve('0 1\n') == '1\n'
    assert solve('0 23\n') == '23\n'
    assert solve('0 100\n') == '101\n'
    assert solve('1 3\n') == '300\n'
    assert solve('1 27\n') == '2700\n'
    assert solve('1 58\n') == '5800\n'
    assert solve('1 100\n') == '10100\n'
    assert solve('2 4\n') == '40000\n'
    assert solve('2 25\n') == '250000\n'
    assert solve('2 68\n') == '680000\n'
    assert solve('2 99\n') == '990000\n'
    assert solve('2 100\n') == '1010000\n'
    print('OK')

if __name__ == '__main__':
    main()
