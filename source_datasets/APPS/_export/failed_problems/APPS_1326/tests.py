import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n') == '23\n'
    assert solve('100\n') == '26879\n'
    assert solve('10000000\n') == '838627288460105\n'
    assert solve('1\n') == '1\n'
    assert solve('9999991\n') == '838625848460453\n'
    assert solve('7914575\n') == '517994416125999\n'
    assert solve('9999985\n') == '838622848463579\n'
    assert solve('4979445\n') == '199292267097194\n'
    assert solve('9999957\n') == '838618368476391\n'
    assert solve('3690081\n') == '107405575992512\n'
    assert solve('9999912\n') == '838611268523363\n'
    assert solve('6190629\n') == '312205203634150\n'
    assert solve('9999927\n') == '838614108500939\n'
    assert solve('1047202\n') == '7959439195962\n'
    assert solve('9998243\n') == '838323485023281\n'
    assert solve('9998244\n') == '838324294881045\n'
    assert solve('9998245\n') == '838324374867005\n'
    assert solve('9995081\n') == '837778826505181\n'
    assert solve('9995082\n') == '837779466190429\n'
    assert solve('9995083\n') == '837779626111757\n'
    print('OK')

if __name__ == '__main__':
    main()
