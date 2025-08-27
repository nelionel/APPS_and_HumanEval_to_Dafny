import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2\n86400 86398\n') == '2\n'
    assert solve('2 86400\n0 86400\n') == '1\n'
    assert solve('2 86400\n1 86399\n') == '2\n'
    assert solve('100 1000000\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n') == '12\n'
    assert solve('1 1\n86399\n') == '1\n'
    assert solve('6 1200\n86400 86400 86000 86000 86000 86400\n') == '5\n'
    assert solve('6 1200\n86400 86400 86000 86000 86001 86399\n') == '6\n'
    assert solve('4 172799\n1 1 86400 0\n') == '4\n'
    assert solve('4 172799\n0 86400 86399 0\n') == '4\n'
    assert solve('6 1\n1 1 86400 1 86399 1\n') == '1\n'
    assert solve('4 1\n86400 86399 86400 86400\n') == '2\n'
    assert solve('4 1\n86400 86400 0 86400\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
