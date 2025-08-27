import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n100\n30\n') == '2100.000000000000000\n'
    assert solve('2\n60 50\n34 38\n') == '2632.000000000000000\n'
    assert solve('3\n12 14 2\n6 2 7\n') == '76.000000000000000\n'
    assert solve('1\n9\n10\n') == '20.250000000000000000\n'
    assert solve('10\n64 55 27 35 76 119 7 18 49 100\n29 19 31 39 27 48 41 87 55 70\n') == '20291.000000000000\n'
    print('OK')

if __name__ == '__main__':
    main()
