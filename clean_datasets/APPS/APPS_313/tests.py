import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n0 1 0 1 1\n') == '4\n'
    assert solve('7\n1 0 1 0 0 1 0\n') == '4\n'
    assert solve('1\n0\n') == '0\n'
    assert solve('1\n1\n') == '1\n'
    assert solve('2\n0 0\n') == '0\n'
    assert solve('2\n0 1\n') == '1\n'
    assert solve('2\n1 0\n') == '1\n'
    assert solve('2\n1 1\n') == '2\n'
    assert solve('10\n0 0 0 0 0 0 0 0 0 0\n') == '0\n'
    assert solve('9\n1 1 1 1 1 1 1 1 1\n') == '9\n'
    assert solve('11\n0 0 0 0 0 0 0 0 0 0 1\n') == '1\n'
    assert solve('12\n1 0 0 0 0 0 0 0 0 0 0 0\n') == '1\n'
    assert solve('20\n1 1 0 1 1 1 1 1 1 1 1 0 1 1 1 0 0 1 0 0\n') == '16\n'
    assert solve('41\n1 1 0 1 0 1 0 0 1 0 1 1 1 0 0 0 1 1 1 0 1 0 1 1 0 1 0 1 0 0 0 0 0 0 1 0 0 1 0 1 1\n') == '28\n'
    assert solve('63\n1 1 0 1 1 0 0 0 1 1 0 0 1 1 1 1 0 1 1 0 1 0 1 1 1 1 1 0 0 0 0 0 0 1 0 0 1 0 0 1 0 1 1 0 0 1 1 0 0 1 1 1 1 0 0 1 1 0 0 1 0 1 0\n') == '39\n'
    assert solve('80\n0 1 1 1 0 1 1 1 1 1 0 0 1 0 1 1 0 1 1 1 0 1 1 1 1 0 1 0 1 0 0 0 1 1 0 1 1 0 0 0 0 1 1 1 0 0 0 1 0 0 1 1 1 0 0 0 0 0 0 1 0 1 0 0 1 0 1 1 1 1 1 0 0 0 1 1 0 0 1 1\n') == '52\n'
    assert solve('99\n1 1 0 0 0 1 0 0 1 1 1 1 0 0 0 1 0 1 1 0 1 1 1 1 0 0 0 0 1 1 1 1 0 1 0 1 0 1 1 1 0 0 1 1 1 0 0 0 1 1 1 0 1 1 1 0 1 0 0 1 1 0 1 0 0 1 1 1 1 0 0 1 1 0 0 1 0 1 1 1 0 1 1 0 1 0 0 1 0 1 0 1 0 1 1 0 1 0 1\n') == '72\n'
    assert solve('100\n0 1 1 0 1 1 0 0 1 1 0 1 1 1 1 1 0 0 1 1 1 0 0 0 0 1 1 0 0 1 0 0 1 0 0 0 0 1 1 1 1 1 1 0 0 1 1 0 0 0 0 1 0 1 1 1 0 1 1 0 1 0 0 0 0 0 1 0 1 1 0 0 1 1 0 1 1 0 0 1 1 1 0 1 1 1 1 1 1 0 0 1 1 1 1 0 1 1 1 0\n') == '65\n'
    assert solve('11\n0 1 1 0 0 0 0 0 0 0 0\n') == '2\n'
    assert solve('11\n0 1 0 1 0 0 1 1 0 1 1\n') == '8\n'
    print('OK')

if __name__ == '__main__':
    main()
