import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\n4 3 5 1 2 2 1\n') == '5\n1 1 2 3 2 \n'
    assert solve('5\n3 7 5 1 5\n') == '2\n5 5 \n'
    assert solve('3\n5 1 4\n') == '2\n4 5 \n'
    assert solve('7\n2 2 3 2 1 2 2\n') == '7\n1 2 2 2 2 3 2 \n'
    assert solve('1\n1\n') == '1\n1 \n'
    assert solve('10\n2 3 6 7 4 6 3 2 6 6\n') == '5\n2 2 3 4 3 \n'
    assert solve('5\n20 21 22 23 24\n') == '2\n20 21 \n'
    assert solve('4\n200000 200000 200000 200000\n') == '4\n200000 200000 200000 200000 \n'
    assert solve('3\n200000 200000 200000\n') == '3\n200000 200000 200000 \n'
    assert solve('2\n200000 200000\n') == '2\n200000 200000 \n'
    assert solve('1\n200000\n') == '1\n200000 \n'
    print('OK')

if __name__ == '__main__':
    main()
