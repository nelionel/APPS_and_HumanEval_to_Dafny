import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 6 15\n') == 'No\n'
    assert solve('3 2 7\n') == 'Yes\n'
    assert solve('6 11 6\n') == 'Yes\n'
    assert solve('3 12 15\n') == 'Yes\n'
    assert solve('5 5 10\n') == 'Yes\n'
    assert solve('6 6 7\n') == 'No\n'
    assert solve('1 1 20\n') == 'Yes\n'
    assert solve('12 14 19\n') == 'No\n'
    assert solve('15 12 26\n') == 'No\n'
    assert solve('2 4 8\n') == 'Yes\n'
    assert solve('4 5 30\n') == 'Yes\n'
    assert solve('4 5 48\n') == 'Yes\n'
    assert solve('2 17 105\n') == 'Yes\n'
    assert solve('10 25 282\n') == 'No\n'
    assert solve('6 34 323\n') == 'No\n'
    assert solve('2 47 464\n') == 'Yes\n'
    assert solve('4 53 113\n') == 'Yes\n'
    assert solve('6 64 546\n') == 'Yes\n'
    assert solve('1 78 725\n') == 'Yes\n'
    assert solve('1 84 811\n') == 'Yes\n'
    print('OK')

if __name__ == '__main__':
    main()
