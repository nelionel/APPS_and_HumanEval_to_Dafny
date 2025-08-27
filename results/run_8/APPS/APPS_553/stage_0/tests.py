import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n000000\n999999\n') == '2\n'
    assert solve('6\n211111\n212111\n222111\n111111\n112111\n121111\n') == '0\n'
    assert solve('1\n123456\n') == '6\n'
    assert solve('2\n000000\n099999\n') == '2\n'
    assert solve('2\n000000\n009999\n') == '1\n'
    assert solve('2\n000000\n000999\n') == '1\n'
    assert solve('2\n000000\n000099\n') == '0\n'
    assert solve('2\n000000\n000009\n') == '0\n'
    assert solve('1\n000000\n') == '6\n'
    assert solve('1\n999999\n') == '6\n'
    assert solve('10\n946965\n781372\n029568\n336430\n456975\n119377\n179098\n925374\n878716\n461563\n') == '1\n'
    assert solve('10\n878711\n193771\n965021\n617901\n333641\n307811\n989461\n461561\n956811\n253741\n') == '1\n'
    assert solve('10\n116174\n914694\n615024\n115634\n717464\n910984\n513744\n111934\n915684\n817874\n') == '0\n'
    assert solve('10\n153474\n155468\n151419\n151479\n158478\n159465\n150498\n157416\n150429\n159446\n') == '0\n'
    assert solve('10\n141546\n941544\n141547\n041542\n641545\n841547\n941540\n741544\n941548\n641549\n') == '0\n'
    assert solve('10\n114453\n114456\n114457\n114450\n114459\n114451\n114458\n114452\n114455\n114454\n') == '0\n'
    assert solve('5\n145410\n686144\n859775\n922809\n470967\n') == '2\n'
    assert solve('9\n145410\n686144\n859775\n922809\n470967\n234531\n597023\n318298\n701652\n') == '2\n'
    assert solve('10\n145410\n686144\n859775\n922809\n470967\n234531\n597023\n318298\n701652\n063386\n') == '2\n'
    assert solve('20\n145410\n686144\n766870\n859775\n922809\n470967\n034349\n318920\n019664\n667953\n295078\n908733\n691385\n774622\n325695\n443254\n817406\n984471\n512092\n635832\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
