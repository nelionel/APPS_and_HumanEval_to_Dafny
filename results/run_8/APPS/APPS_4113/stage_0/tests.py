import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('11\n') == 'Yes\n'
    assert solve('40\n') == 'Yes\n'
    assert solve('3\n') == 'No\n'
    assert solve('1\n') == 'No\n'
    assert solve('2\n') == 'No\n'
    assert solve('4\n') == 'Yes\n'
    assert solve('5\n') == 'No\n'
    assert solve('6\n') == 'No\n'
    assert solve('7\n') == 'Yes\n'
    assert solve('8\n') == 'Yes\n'
    assert solve('9\n') == 'No\n'
    assert solve('10\n') == 'No\n'
    assert solve('12\n') == 'Yes\n'
    assert solve('13\n') == 'No\n'
    assert solve('15\n') == 'Yes\n'
    assert solve('16\n') == 'Yes\n'
    assert solve('17\n') == 'No\n'
    assert solve('19\n') == 'Yes\n'
    assert solve('20\n') == 'Yes\n'
    assert solve('56\n') == 'Yes\n'
    print('OK')

if __name__ == '__main__':
    main()
