import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 1 2\n1\n') == '6\n'
    assert solve('9 2 26\n2 3\n') == '150352234\n'
    assert solve('12 3 1\n2 5 6\n') == '1\n'
    assert solve('2 1 1\n1\n') == '1\n'
    assert solve('2 1 234\n1\n') == '27495\n'
    assert solve('6 2 5\n1 3\n') == '4875\n'
    assert solve('2 1 1000000000\n1\n') == '858035449\n'
    assert solve('1000000000 1 1\n1\n') == '1\n'
    assert solve('1000000000 2 2\n1 500000000\n') == '933660593\n'
    assert solve('8 1 8\n2\n') == '8519680\n'
    print('OK')

if __name__ == '__main__':
    main()
