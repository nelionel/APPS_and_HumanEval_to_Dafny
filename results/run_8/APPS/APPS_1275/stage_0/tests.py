import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 1\n') == '4\n'
    assert solve('2525 -425\n') == '10314607400\n'
    assert solve('1 0\n') == '1\n'
    assert solve('42687 -70956\n') == '499532571369\n'
    assert solve('23294 13184\n') == '5523272501050\n'
    assert solve('97692 12674\n') == '606889464360839\n'
    assert solve('24115 24178\n') == '2319008467426\n'
    assert solve('66977 75123\n') == '33936530568560\n'
    assert solve('55684 -111366\n') == '1\n'
    assert solve('13582 27162\n') == '1\n'
    assert solve('79303 -158603\n') == '4\n'
    assert solve('76435 152867\n') == '4\n'
    assert solve('100000 51090\n') == '472325111688955\n'
    assert solve('100000 -8286\n') == '660085336344685\n'
    assert solve('100000 -87789\n') == '234266710631140\n'
    assert solve('100000 182670\n') == '867449969945\n'
    assert solve('100000 -38560\n') == '546646229688720\n'
    assert solve('100000 -199998\n') == '1\n'
    assert solve('100000 199998\n') == '1\n'
    assert solve('100000 -199997\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
