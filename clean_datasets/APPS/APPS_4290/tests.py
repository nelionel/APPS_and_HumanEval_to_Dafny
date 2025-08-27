import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 1\n') == '1\n'
    assert solve('4 3\n') == '9\n'
    assert solve('1 1\n') == '0\n'
    assert solve('13 3\n') == '81\n'
    assert solve('0 3\n') == '3\n'
    assert solve('19 0\n') == '171\n'
    assert solve('100 100\n') == '9900\n'
    assert solve('91 59\n') == '5806\n'
    assert solve('85 60\n') == '5340\n'
    assert solve('57 72\n') == '4152\n'
    assert solve('12 3\n') == '69\n'
    assert solve('27 16\n') == '471\n'
    print('OK')

if __name__ == '__main__':
    main()
