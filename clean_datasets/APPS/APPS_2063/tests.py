import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 2 3\n2 2 2 2 1 1\n') == '2\n'
    assert solve('2 5 1\n5 8\n') == '9\n'
    assert solve('1 1 1\n1\n') == '2\n'
    assert solve('3 2 3\n999999998 999999998 999999998\n') == '1000000000\n'
    assert solve('10 8 3\n499 498 497 497 497 497 497 497 498 499\n') == '500\n'
    assert solve('11 18 8\n4996 4993 4988 4982 4982 4982 4982 4982 4986 4989 4994\n') == '5000\n'
    assert solve('1 100000 1\n1000000000\n') == '1000100000\n'
    assert solve('4 100 3\n1 100000 100000 1\n') == '51\n'
    print('OK')

if __name__ == '__main__':
    main()
