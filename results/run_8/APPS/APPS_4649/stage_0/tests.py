import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n5 2\nBGGGG\n5 3\nRBRGR\n5 5\nBBBRR\n') == '1\n0\n3\n'
    assert solve('1\n18 2\nRBGGGRBBGRRBBGGGGB\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
