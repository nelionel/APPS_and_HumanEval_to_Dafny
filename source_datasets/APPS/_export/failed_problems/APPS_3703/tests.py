import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 1\n') == '6'
    assert solve('10 2\n') == '4'
    assert solve('640 15\n') == '2'
    assert solve('641 17\n') == '2'
    assert solve('641 2000\n') == '1'
    assert solve('961 2\n') == '930'
    assert solve('524288 1000000000000\n') == '1'
    assert solve('557056 12\n') == '8192'
    assert solve('999961 19\n') == '512'
    assert solve('891581 1\n') == '889692'
    assert solve('500009 1\n') == '500008'
    assert solve('549755813888 2\n') == '877905026'
    assert solve('893277279607 1\n') == '275380949'
    assert solve('500000000023 2\n') == '999996529'
    assert solve('999999999937 1\n') == '999992943'
    assert solve('549755813888 38\n') == '1048576'
    assert solve('549755813888 100000\n') == '1'
    assert solve('847288609443 47\n') == '6'
    assert solve('847288609443 200\n') == '1'
    assert solve('999999999937 10000000000\n') == '1'
    print('OK')

if __name__ == '__main__':
    main()
