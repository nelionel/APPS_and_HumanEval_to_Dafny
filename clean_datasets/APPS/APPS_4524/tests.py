import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 4\n1010\n1101\n') == '12\n'
    assert solve('4 5\n1001\n10101\n') == '11\n'
    assert solve('5 5\n11111\n11111\n') == '57\n'
    print('OK')

if __name__ == '__main__':
    main()
