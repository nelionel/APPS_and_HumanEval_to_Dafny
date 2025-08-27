import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 3\n1 2 3 2 4 3 1\n') == '1 2 3 \n'
    assert solve('10 4\n1 3 1 3 10 3 7 7 12 3\n') == '1 3 3 7 \n'
    assert solve('15 2\n1 2 1 1 1 2 1 1 2 1 2 1 1 1 1\n') == '1 1 \n'
    assert solve('2 2\n1 1\n') == '1 1 \n'
    assert solve('5 2\n2 2 2 3 1\n') == '1 2 \n'
    assert solve('6 2\n1 2 2 3 4 4\n') == '2 4 \n'
    assert solve('1 1\n1\n') == '1 \n'
    assert solve('12 5\n1 1 1 1 1 1 2 2 2 2 2 2\n') == '1 1 1 2 2 \n'
    assert solve('40 3\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 2 2 2 2 2 2 2 2 2 2 2 2 3 3 3 3 3 3 3 3 3 3\n') == '1 2 3 \n'
    assert solve('20 10\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1\n') == '1 1 1 1 1 1 1 1 1 1 \n'
    assert solve('30 15\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 2 2 2 2 2 2 2 2 2 2\n') == '1 1 1 1 1 1 1 1 1 1 2 2 2 2 2 \n'
    assert solve('36 17\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 2 2 2 2 2 2 2 2 3 3 3 3 3 3 3 3 3\n') == '1 1 1 1 1 1 1 1 1 2 2 2 2 3 3 3 3 \n'
    assert solve('8 4\n1 1 1 1 1 1 2 2\n') == '1 1 1 2 \n'
    print('OK')

if __name__ == '__main__':
    main()
