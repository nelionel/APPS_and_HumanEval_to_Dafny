import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('119\n') == '991\n'
    assert solve('999\n') == '111\n'
    assert solve('191\n') == '919\n'
    assert solve('111\n') == '999\n'
    assert solve('191\n') == '919\n'
    assert solve('199\n') == '911\n'
    assert solve('911\n') == '199\n'
    assert solve('919\n') == '191\n'
    assert solve('991\n') == '119\n'
    print('OK')

if __name__ == '__main__':
    main()
