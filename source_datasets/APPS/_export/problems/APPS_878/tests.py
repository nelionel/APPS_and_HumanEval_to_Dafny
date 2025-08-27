import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n2 1 3\n') == 'Finite\n7\n'
    assert solve('3\n1 2 3\n') == 'Infinite\n'
    assert solve('99\n3 1 3 1 3 1 2 1 3 1 3 1 2 1 3 1 3 1 3 1 3 1 2 1 2 1 3 1 2 1 2 1 3 1 3 1 2 1 3 1 3 1 3 1 3 1 2 1 2 1 3 1 3 1 2 1 2 1 2 1 3 1 3 1 3 1 2 1 2 1 3 1 2 1 2 1 3 1 3 1 2 1 3 1 3 1 2 1 3 1 3 1 3 1 3 1 2 1 2\n') == 'Finite\n341\n'
    assert solve('100\n3 1 3 1 2 1 2 3 1 2 3 2 3 2 3 2 3 1 2 1 2 3 1 2 3 2 1 2 1 3 2 3 1 2 3 1 2 3 1 3 2 1 2 1 3 2 1 2 1 3 1 3 2 1 2 1 2 1 2 3 2 1 2 1 2 3 2 3 2 1 3 2 1 2 1 2 1 3 1 3 1 2 1 2 3 2 1 2 3 2 3 1 3 2 3 1 2 3 2 3\n') == 'Infinite\n'
    assert solve('100\n1 2 1 2 1 2 1 2 1 3 1 3 1 2 1 3 1 2 1 3 1 2 1 3 1 2 1 2 1 3 1 2 1 2 1 3 1 3 1 2 1 2 1 3 1 2 1 3 1 3 1 3 1 3 1 3 1 3 1 3 1 2 1 3 1 3 1 3 1 2 1 2 1 2 1 2 1 2 1 2 1 3 1 3 1 2 1 2 1 2 1 3 1 2 1 3 1 2 1 2\n') == 'Finite\n331\n'
    assert solve('100\n1 3 2 3 2 1 3 2 3 1 2 1 3 1 2 1 3 1 2 1 3 2 3 2 1 2 1 3 2 1 3 2 3 1 3 1 3 1 3 1 3 2 3 2 3 2 3 1 2 1 2 3 1 3 2 3 2 3 2 3 2 3 2 1 3 1 2 3 1 2 3 2 1 2 3 1 2 1 3 2 1 2 1 2 1 3 1 2 1 2 1 2 3 1 2 1 3 1 3 1\n') == 'Infinite\n'
    assert solve('99\n1 2 1 2 1 2 1 3 1 2 1 3 1 3 1 2 1 3 1 3 1 2 1 2 1 2 1 3 1 3 1 3 1 3 1 3 1 3 1 2 1 3 1 2 1 3 1 3 1 2 1 2 1 3 1 2 1 2 1 2 1 3 1 2 1 2 1 3 1 2 1 2 1 3 1 3 1 2 1 2 1 3 1 2 1 3 1 2 1 3 1 3 1 3 1 2 1 3 1\n') == 'Finite\n331\n'
    assert solve('100\n2 1 3 1 3 1 3 1 2 1 2 1 3 1 2 1 3 1 2 1 3 1 2 1 3 1 3 1 3 1 2 1 2 1 2 1 3 1 3 1 2 1 2 1 2 1 2 1 2 1 2 1 3 1 2 1 2 1 3 1 3 1 2 1 2 1 2 1 3 1 2 1 2 1 3 1 2 1 3 1 3 1 3 1 2 1 2 1 3 1 2 1 2 1 2 1 3 1 3 1\n') == 'Finite\n329\n'
    assert solve('2\n3 2\n') == 'Infinite\n'
    assert solve('3\n3 1 2\n') == 'Finite\n6\n'
    assert solve('11\n3 1 2 1 3 1 2 1 3 1 2\n') == 'Finite\n32\n'
    assert solve('2\n3 1\n') == 'Finite\n4\n'
    assert solve('4\n1 3 1 2\n') == 'Finite\n10\n'
    assert solve('4\n3 1 2 3\n') == 'Infinite\n'
    assert solve('8\n3 1 2 1 3 1 2 1\n') == 'Finite\n22\n'
    assert solve('8\n3 1 2 1 3 1 3 1\n') == 'Finite\n25\n'
    assert solve('2\n1 2\n') == 'Finite\n3\n'
    assert solve('4\n3 1 2 1\n') == 'Finite\n9\n'
    assert solve('16\n3 1 2 1 3 1 2 1 2 1 3 1 3 1 2 1\n') == 'Finite\n49\n'
    assert solve('5\n3 1 2 1 2\n') == 'Finite\n12\n'
    print('OK')

if __name__ == '__main__':
    main()
