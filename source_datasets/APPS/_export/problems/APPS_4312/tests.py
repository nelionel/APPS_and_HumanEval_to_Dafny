import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10 9 10 10\n') == 'No\n'
    assert solve('46 4 40 5\n') == 'Yes\n'
    assert solve('85 7 30 19\n') == 'Yes\n'
    assert solve('85 7 23 19\n') == 'Yes\n'
    assert solve('85 7 38 19\n') == 'No\n'
    assert solve('100 1 100 1\n') == 'Yes\n'
    assert solve('25 5 20 8\n') == 'Yes\n'
    assert solve('35 4 29 5\n') == 'No\n'
    assert solve('38 11 7 79\n') == 'Yes\n'
    assert solve('45 13 80 90\n') == 'No\n'
    assert solve('52 62 6 48\n') == 'Yes\n'
    assert solve('59 11 32 59\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
