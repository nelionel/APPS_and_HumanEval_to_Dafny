import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\nLRLR\n') == '5\n'
    assert solve('1\nL\n') == '2\n'
    assert solve('13\nLRLLLLRRLLRLR\n') == '14\n'
    assert solve('2\nLR\n') == '3\n'
    assert solve('1\nR\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
