import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n)\n(()\n') == 'Yes\n'
    assert solve('2\n)(\n()\n') == 'No\n'
    assert solve('4\n((()))\n((((((\n))))))\n()()()\n') == 'Yes\n'
    assert solve('3\n(((\n)\n)\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
