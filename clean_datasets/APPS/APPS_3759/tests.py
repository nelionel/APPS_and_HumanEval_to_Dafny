import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == '4\n'
    assert solve('2\n') == '8\n'
    assert solve('3\n') == '16\n'
    assert solve('4\n') == '20\n'
    assert solve('0\n') == '1\n'
    assert solve('30426905\n') == '172120564\n'
    assert solve('38450759\n') == '217510336\n'
    assert solve('743404\n') == '4205328\n'
    assert solve('3766137\n') == '21304488\n'
    assert solve('19863843\n') == '112366864\n'
    assert solve('24562258\n') == '138945112\n'
    assert solve('24483528\n') == '138499748\n'
    assert solve('25329968\n') == '143287936\n'
    assert solve('31975828\n') == '180882596\n'
    assert solve('2346673\n') == '13274784\n'
    assert solve('17082858\n') == '96635236\n'
    assert solve('22578061\n') == '127720800\n'
    assert solve('17464436\n') == '98793768\n'
    assert solve('18855321\n') == '106661800\n'
    assert solve('614109\n') == '3473924\n'
    print('OK')

if __name__ == '__main__':
    main()
