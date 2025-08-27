import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\n10 3 6 4\n11 3 6 4\n5 9 4 10\n6 5 2 3\n1 1 1 1\n3947465 47342 338129 123123\n234123843 13 361451236 361451000\n') == '27\n27\n9\n-1\n1\n6471793\n358578060125049\n'
    assert solve('1\n123456 12345 34399 34383\n') == '238913400\n'
    assert solve('1\n2 5 6 34383\n') == '5\n'
    assert solve('1\n10 3 34386 34383\n') == '103161\n'
    print('OK')

if __name__ == '__main__':
    main()
