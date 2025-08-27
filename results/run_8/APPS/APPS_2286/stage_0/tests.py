import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n011\n101\n110\n') == '0 0 0 6 \n'
    assert solve('4\n0101\n1000\n0001\n1010\n') == '2 2 6 2 2 6 2 2 \n'
    assert solve('2\n01\n10\n') == '0 2 \n'
    assert solve('2\n00\n00\n') == '2 0 \n'
    assert solve('5\n01001\n10110\n01010\n01101\n10010\n') == '2 2 6 2 6 14 10 6 2 6 14 14 2 14 6 14 \n'
    print('OK')

if __name__ == '__main__':
    main()
