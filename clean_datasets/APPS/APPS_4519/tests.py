import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n8 5\n11011010\n7 9\n1111100\n7 11\n1111100\n') == '01011110\n0101111\n0011111\n'
    assert solve('2\n8 5\n11011010\n7 9\n1111100\n') == '01011110\n0101111\n'
    assert solve('1\n2 1\n00\n') == '00\n'
    print('OK')

if __name__ == '__main__':
    main()
