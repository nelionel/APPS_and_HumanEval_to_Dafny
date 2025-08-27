import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n') == '1 2\n'
    assert solve('4\n') == '1 3\n'
    assert solve('12\n') == '5 7\n'
    assert solve('34\n') == '15 19\n'
    assert solve('13\n') == '6 7\n'
    assert solve('11\n') == '5 6\n'
    assert solve('24\n') == '11 13\n'
    assert solve('17\n') == '8 9\n'
    assert solve('10\n') == '3 7\n'
    assert solve('69\n') == '34 35\n'
    assert solve('100\n') == '49 51\n'
    assert solve('57\n') == '28 29\n'
    assert solve('1000\n') == '499 501\n'
    assert solve('999\n') == '499 500\n'
    assert solve('998\n') == '497 501\n'
    assert solve('997\n') == '498 499\n'
    assert solve('996\n') == '497 499\n'
    assert solve('995\n') == '497 498\n'
    assert solve('994\n') == '495 499\n'
    assert solve('5\n') == '2 3\n'
    print('OK')

if __name__ == '__main__':
    main()
