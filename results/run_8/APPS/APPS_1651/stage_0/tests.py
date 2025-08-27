import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n') == 'Yes\n'
    assert solve('1000000000000 1\n') == 'No\n'
    assert solve('2 1\n') == 'Yes\n'
    assert solve('1000000000000 999999999999\n') == 'Yes\n'
    assert solve('50000000002 100000000000\n') == 'Yes\n'
    assert solve('2000000 1000000000000\n') == 'Yes\n'
    assert solve('7449088 3336990720\n') == 'Yes\n'
    assert solve('978530427494 321593407609\n') == 'No\n'
    assert solve('6064022 70812167400\n') == 'Yes\n'
    assert solve('203939391324 871114841657\n') == 'No\n'
    assert solve('3059787769 226424289430\n') == 'Yes\n'
    assert solve('119381456309 353176041209\n') == 'No\n'
    assert solve('1060 67456\n') == 'Yes\n'
    assert solve('340495452843 898402507961\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
