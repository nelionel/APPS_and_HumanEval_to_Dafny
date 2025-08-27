import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['10 ', '', '']) == ['0']
    assert solve(['13', '', '']) == ['1']
    assert solve(['14', '', '']) == ['1']
    assert solve(['15', '', '']) == ['7']
    print('OK')

if __name__ == '__main__':
    main()
