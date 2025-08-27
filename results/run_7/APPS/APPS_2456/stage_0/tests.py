import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n3 4\n3 2\n3 1\n13 7\n1010000 9999999\n') == '4\n3\n1\n28\n510049495001\n'
    assert solve('1\n1 1\n') == '1\n'
    assert solve('1\n632934461 955818012\n') == '200303015644213031\n'
    print('OK')

if __name__ == '__main__':
    main()
