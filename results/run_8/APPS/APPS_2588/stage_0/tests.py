import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n8 2 5\n00110010\n8 1 1\n00110010\n9 100000000 100000000\n010101010\n2 5 1\n00\n') == '94\n25\n2900000000\n13\n'
    assert solve('2\n2 3 5\n00\n12 4 7\n011101011100\n') == '21\n217\n'
    print('OK')

if __name__ == '__main__':
    main()
