import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1 1\n') == '8\n'
    assert solve('1 2 2\n') == '63\n'
    assert solve('1 3 5\n') == '3264\n'
    assert solve('6 2 9\n') == '813023575\n'
    assert solve('7 3 7\n') == '807577560\n'
    assert solve('135 14 39\n') == '414849507\n'
    assert solve('5000 5000 5000\n') == '986778560\n'
    assert solve('2 1 1\n') == '18\n'
    assert solve('1 1 3\n') == '32\n'
    assert solve('1 2 3\n') == '156\n'
    assert solve('4 1 2\n') == '315\n'
    assert solve('5 9 4\n') == '661093467\n'
    assert solve('4 2 5\n') == '326151\n'
    assert solve('9 4 10\n') == '391175867\n'
    assert solve('16 8 29\n') == '349763770\n'
    assert solve('17 46 45\n') == '518654435\n'
    assert solve('28 47 1\n') == '517406193\n'
    assert solve('94 87 10\n') == '846321893\n'
    assert solve('84 29 61\n') == '391253501\n'
    assert solve('179 856 377\n') == '518957210\n'
    print('OK')

if __name__ == '__main__':
    main()
