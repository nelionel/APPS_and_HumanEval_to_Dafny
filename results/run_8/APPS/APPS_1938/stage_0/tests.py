import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n1 2\n1 3\n2 3\n') == '5\n'
    assert solve('3 3\n1 3\n1 3\n1 3\n') == '3\n'
    assert solve('3 1\n1 2\n2 3\n3 4\n') == '6\n'
    assert solve('1 1\n45 70\n') == '26\n'
    assert solve('1 1\n-35 -8\n') == '28\n'
    assert solve('1 1\n-79 -51\n') == '29\n'
    assert solve('2 2\n26 99\n-56 40\n') == '15\n'
    assert solve('9 6\n-44 -29\n-11 85\n11 84\n-63 1\n75 89\n-37 61\n14 73\n78 88\n-22 -18\n') == '0\n'
    assert solve('2 2\n-93 -22\n12 72\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
