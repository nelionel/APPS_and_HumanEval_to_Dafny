import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10\n') == '5\n'
    assert solve('50\n') == '13\n'
    assert solve('10000000019\n') == '10000000018\n'
    assert solve('1000000000000\n') == '1999998\n'
    assert solve('2\n') == '1\n'
    assert solve('999999999999\n') == '1999998\n'
    assert solve('549755813888\n') == '1572862\n'
    assert solve('200560490130\n') == '895679\n'
    assert solve('963761198400\n') == '1963426\n'
    assert solve('999966000289\n') == '1999964\n'
    assert solve('999999999711\n') == '1999998\n'
    assert solve('926260863806\n') == '3067089253\n'
    assert solve('723195876530\n') == '3964051\n'
    assert solve('684960362090\n') == '1657771\n'
    assert solve('562620598226\n') == '2275153\n'
    assert solve('828717795332\n') == '1852066\n'
    assert solve('673818094825\n') == '1655828\n'
    assert solve('650444965792\n') == '2973815\n'
    assert solve('949419762981\n') == '110624888\n'
    assert solve('613921846801\n') == '613921846800\n'
    print('OK')

if __name__ == '__main__':
    main()
