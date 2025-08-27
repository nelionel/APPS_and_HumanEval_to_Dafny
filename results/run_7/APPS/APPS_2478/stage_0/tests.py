import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n())\n') == '(())\n'
    assert solve('6\n)))())\n') == '(((()))())\n'
    assert solve('8\n))))((((\n') == '(((())))(((())))\n'
    print('OK')

if __name__ == '__main__':
    main()
