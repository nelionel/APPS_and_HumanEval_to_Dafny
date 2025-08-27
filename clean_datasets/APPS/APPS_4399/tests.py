import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('ABA\n') == 'Yes\n'
    assert solve('BBA\n') == 'Yes\n'
    assert solve('BBB\n') == 'No\n'
    assert solve('BAB\n') == 'Yes\n'
    assert solve('AAB\n') == 'Yes\n'
    assert solve('ABB\n') == 'Yes\n'
    assert solve('AAA\n') == 'No\n'
    assert solve('BAA\n') == 'Yes\n'
    print('OK')

if __name__ == '__main__':
    main()
