import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n31 31 30 31\n') == 'Yes\n\n'
    assert solve('2\n30 30\n') == 'No\n\n'
    assert solve('5\n29 31 30 31 30\n') == 'Yes\n\n'
    assert solve('3\n31 28 30\n') == 'No\n\n'
    assert solve('3\n31 31 28\n') == 'Yes\n\n'
    assert solve('24\n29 28 31 30 31 30 31 31 30 31 30 31 31 29 31 30 31 30 31 31 30 31 30 31\n') == 'No\n\n'
    assert solve('4\n31 29 31 30\n') == 'Yes\n\n'
    assert solve('24\n31 28 31 30 31 30 31 31 30 31 30 31 31 29 31 30 31 30 31 31 30 31 30 31\n') == 'Yes\n\n'
    assert solve('8\n31 29 31 30 31 30 31 31\n') == 'Yes\n\n'
    assert solve('1\n29\n') == 'Yes\n\n'
    assert solve('1\n31\n') == 'Yes\n\n'
    assert solve('11\n30 31 30 31 31 30 31 30 31 31 28\n') == 'Yes\n\n'
    assert solve('21\n30 31 30 31 31 28 31 30 31 30 31 31 30 31 30 31 31 28 31 30 31\n') == 'Yes\n\n'
    assert solve('2\n30 31\n') == 'Yes\n\n'
    assert solve('7\n28 31 30 31 30 31 31\n') == 'Yes\n\n'
    assert solve('4\n28 31 30 31\n') == 'Yes\n\n'
    assert solve('9\n31 31 29 31 30 31 30 31 31\n') == 'Yes\n\n'
    assert solve('4\n31 28 31 30\n') == 'Yes\n\n'
    assert solve('2\n31 31\n') == 'Yes\n\n'
    assert solve('17\n31 30 31 30 31 31 28 31 30 31 30 31 31 30 31 30 31\n') == 'Yes\n\n'
    print('OK')

if __name__ == '__main__':
    main()
