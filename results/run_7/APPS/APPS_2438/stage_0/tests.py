import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\nAABBB\n') == '6\n'
    assert solve('3\nAAA\n') == '3\n'
    assert solve('7\nAAABABB\n') == '15\n'
    print('OK')

if __name__ == '__main__':
    main()
