import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == '8\n'
    assert solve('6\n') == '888\n'
    assert solve('3\n') == '86\n'
    assert solve('4\n') == '88\n'
    assert solve('5\n') == '886\n'
    assert solve('1000000\n') == '-1\n'
    assert solve('1\n') == '6\n'
    assert solve('7\n') == '8886\n'
    assert solve('8\n') == '8888\n'
    assert solve('9\n') == '88886\n'
    assert solve('10\n') == '88888\n'
    assert solve('11\n') == '888886\n'
    assert solve('12\n') == '888888\n'
    assert solve('13\n') == '8888886\n'
    assert solve('14\n') == '8888888\n'
    assert solve('15\n') == '88888886\n'
    assert solve('16\n') == '88888888\n'
    assert solve('17\n') == '888888886\n'
    assert solve('18\n') == '888888888\n'
    assert solve('19\n') == '8888888886\n'
    print('OK')

if __name__ == '__main__':
    main()
