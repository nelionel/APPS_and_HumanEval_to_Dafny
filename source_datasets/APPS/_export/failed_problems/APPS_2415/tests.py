import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('GENIUS\n') == ''
    assert solve('DOCTOR\n') == ''
    assert solve('IRENE\n') == ''
    assert solve('MARY\n') == ''
    assert solve('SMARTPHONE\n') == ''
    assert solve('REVOLVER\n') == ''
    assert solve('HOLMES\n') == ''
    assert solve('WATSON\n') == ''
    print('OK')

if __name__ == '__main__':
    main()
