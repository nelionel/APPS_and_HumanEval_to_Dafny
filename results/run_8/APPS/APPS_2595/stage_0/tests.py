import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10\n10 5\n11 44\n17 21\n1 1\n96 3\n2 128\n1001 1100611139403776\n1000000000000000000 1000000000000000000\n7 1\n10 8\n') == '1\n1\n-1\n0\n2\n2\n14\n0\n-1\n-1\n'
    assert solve('1\n703687441776640 327680\n') == '11\n'
    print('OK')

if __name__ == '__main__':
    main()
