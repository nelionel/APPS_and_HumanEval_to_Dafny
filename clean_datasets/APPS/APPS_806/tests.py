import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 1 3\n') == '3\n'
    assert solve('3 2 2\n') == '1\n'
    assert solve('9 9 99\n') == '711426616\n'
    assert solve('1000 562 6782363\n') == '710038164\n'
    assert solve('200000 1 1000000000\n') == '69063912\n'
    assert solve('1 1 1\n') == '0\n'
    assert solve('3 1000000000 1000000000\n') == '1\n'
    assert solve('120881 536336525 585696606\n') == '915864703\n'
    assert solve('7884 43814 254290\n') == '104223746\n'
    assert solve('3895 1 564243401\n') == '169725536\n'
    assert solve('3253 53 64\n') == '655055602\n'
    assert solve('557 686714962 940820215\n') == '18124659\n'
    assert solve('121382 445163929 988375913\n') == '594431176\n'
    assert solve('2 5 1000\n') == '330672\n'
    assert solve('1 1 1000000000\n') == '333333333\n'
    assert solve('7829 95415 768028\n') == '825109738\n'
    assert solve('7068 1 937301939\n') == '888257552\n'
    assert solve('8256 97 124\n') == '446848838\n'
    assert solve('64 759746120 905671814\n') == '559594890\n'
    assert solve('126028 622192701 881885560\n') == '842053672\n'
    print('OK')

if __name__ == '__main__':
    main()
