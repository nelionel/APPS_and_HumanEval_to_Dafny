import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('AtCoder Beginner Contest\n') == 'ABC\n'
    assert solve('AtCoder Snuke Contest\n') == 'ASC\n'
    assert solve('AtCoder X Contest\n') == 'AXC\n'
    print('OK')

if __name__ == '__main__':
    main()
