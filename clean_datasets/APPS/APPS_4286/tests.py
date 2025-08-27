import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n1 3 3\n2 3 5\n2 1 1\n') == '5\n'
    assert solve('4 0\n1 3 3 7\n') == '16\n'
    assert solve('5 4\n1 2 3 4 5\n1 2 8\n1 3 10\n1 4 7\n1 5 15\n') == '18\n'
    assert solve('10 0\n9 9 5 2 2 5 8 5 1 7\n') == '61\n'
    assert solve('10 1\n2 2 9 7 2 3 7 7 1 1\n5 8 4\n') == '45\n'
    assert solve('10 10\n3 4 5 10 10 9 5 4 7 8\n1 5 5\n10 3 18\n1 7 20\n7 8 20\n10 4 8\n10 2 17\n9 4 2\n7 5 16\n1 8 17\n7 10 18\n') == '67\n'
    assert solve('1 0\n1\n') == '0\n'
    assert solve('1 0\n4\n') == '0\n'
    assert solve('2 1\n72 94\n2 1 24\n') == '24\n'
    assert solve('2 1\n100000000000 100000000000\n1 2 199999999999\n') == '199999999999\n'
    assert solve('3 3\n2 3 1\n1 2 18\n2 3 18\n3 1 18\n') == '7\n'
    assert solve('2 0\n1000000000000 1000000000000\n') == '2000000000000\n'
    print('OK')

if __name__ == '__main__':
    main()
