import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n') == '-2 0\n'
    assert solve('7\n') == '3 2\n'
    assert solve('39\n') == '5 6\n'
    assert solve('14\n') == '-2 -4\n'
    assert solve('94\n') == '8 8\n'
    assert solve('60\n') == '8 0\n'
    assert solve('60\n') == '8 0\n'
    assert solve('59\n') == '7 -2\n'
    assert solve('181994\n') == '154 -492\n'
    assert solve('486639\n') == '-33 806\n'
    assert solve('34514\n') == '13 -214\n'
    assert solve('826594\n') == '-769 562\n'
    assert solve('1000000000000000000\n') == '-418284973 -1154700538\n'
    assert solve('854460\n') == '414 1068\n'
    assert solve('164960\n') == '458 -20\n'
    assert solve('618459\n') == '-797 -222\n'
    assert solve('496181994\n') == '21108 9228\n'
    assert solve('1000000000\n') == '27596 -17836\n'
    assert solve('228939226\n') == '1516 17472\n'
    assert solve('973034514\n') == '27776 16488\n'
    print('OK')

if __name__ == '__main__':
    main()
