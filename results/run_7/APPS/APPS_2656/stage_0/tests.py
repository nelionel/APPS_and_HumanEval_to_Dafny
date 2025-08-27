import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\noof\n') == '575111451\n'
    assert solve('37564\nwhydidyoudesertme\n') == '318008117\n'
    print('OK')

if __name__ == '__main__':
    main()
