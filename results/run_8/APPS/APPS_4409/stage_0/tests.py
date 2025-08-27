import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n2 4 6 6 6\n') == '2\n1 2 3 \n1 1 2 \n'
    assert solve('3\n2 8 10\n') == '2\n2 2 1 \n2 3 2 \n'
    assert solve('4\n1 1 1 1\n') == '0\n'
    assert solve('1\n1234\n') == '0\n'
    assert solve('69\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1\n') == '0\n'
    assert solve('10\n2 3 3 4 1 4 1 4 1 4\n') == '6\n1 3 4 \n1 2 3 \n1 1 2 \n1 5 4 \n1 7 6 \n1 9 8 \n'
    assert solve('4\n0 0 0 1\n') == '1\n2 4 3 \n'
    print('OK')

if __name__ == '__main__':
    main()
