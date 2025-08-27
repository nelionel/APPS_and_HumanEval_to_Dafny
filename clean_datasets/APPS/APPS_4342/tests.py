import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n2 0 0 1 2\n1 2\n2 3\n2 4\n2 5\n') == '1\n'
    assert solve('5\n1 0 0 0 2\n1 2\n2 3\n3 4\n4 5\n') == '4\n'
    assert solve('3\n1 1 2\n2 3\n1 3\n') == '0\n'
    assert solve('2\n2 1\n1 2\n') == '1\n'
    assert solve('2\n1 2\n1 2\n') == '1\n'
    assert solve('3\n1 2 1\n1 3\n2 3\n') == '1\n'
    assert solve('5\n1 2 2 0 2\n1 2\n1 5\n3 5\n4 5\n') == '0\n'
    assert solve('6\n1 2 1 2 1 0\n1 5\n2 3\n3 5\n3 6\n4 5\n') == '0\n'
    assert solve('10\n1 2 0 0 1 1 1 1 0 1\n1 3\n1 5\n2 10\n3 4\n3 8\n4 6\n4 7\n6 9\n9 10\n') == '1\n'
    assert solve('20\n1 2 1 1 0 0 0 1 1 1 0 0 0 1 0 2 0 2 1 1\n1 20\n2 3\n2 4\n2 14\n2 18\n3 10\n5 15\n5 16\n6 17\n7 15\n8 15\n9 17\n9 20\n11 14\n12 18\n12 20\n13 19\n15 17\n18 19\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
