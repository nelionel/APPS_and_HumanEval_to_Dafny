import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3 3\n1 1 3\n2 2 1\n1 2 2\n') == '3 1 3 \n2 2 2 \n0 1 0 \n'
    assert solve('5 3 5\n1 1 1\n1 3 1\n1 5 1\n2 1 1\n2 3 1\n') == '1 1 1 \n1 0 1 \n1 1 1 \n1 0 1 \n1 1 1 \n'
    assert solve('5 5 4\n1 2 1\n1 4 1\n2 2 1\n2 4 1\n') == '0 1 0 1 0 \n1 1 1 1 1 \n0 1 0 1 0 \n1 1 1 1 1 \n0 1 0 1 0 \n'
    assert solve('4 6 8\n1 2 1\n2 2 2\n2 5 2\n1 1 1\n1 4 1\n1 3 2\n2 1 1\n2 6 1\n') == '1 1 1 1 1 1 \n1 2 1 1 2 1 \n1 2 2 2 2 1 \n1 1 1 1 1 1 \n'
    assert solve('2 2 3\n1 1 1\n1 2 1\n2 1 2\n') == '2 1 \n2 1 \n'
    assert solve('1 2 4\n1 1 1\n2 1 2\n2 2 3\n1 1 4\n') == '4 4 \n'
    assert solve('2 1 5\n1 1 7\n1 2 77\n2 1 777\n1 1 77\n1 2 7\n') == '77 \n7 \n'
    assert solve('2 1 1\n1 2 1000000000\n') == '0 \n1000000000 \n'
    assert solve('1 2 1\n2 2 1000000000\n') == '0 1000000000 \n'
    assert solve('10 1 1\n2 1 1000000000\n') == '1000000000 \n1000000000 \n1000000000 \n1000000000 \n1000000000 \n1000000000 \n1000000000 \n1000000000 \n1000000000 \n1000000000 \n'
    assert solve('1 10 1\n1 1 1000000000\n') == '1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 \n'
    assert solve('1 1 1\n1 1 1\n') == '1 \n'
    assert solve('1 1 1\n1 1 1000000000\n') == '1000000000 \n'
    assert solve('1 1 2\n1 1 123\n1 1 321\n') == '321 \n'
    assert solve('1 1 2\n1 1 321\n1 1 123\n') == '123 \n'
    print('OK')

if __name__ == '__main__':
    main()
