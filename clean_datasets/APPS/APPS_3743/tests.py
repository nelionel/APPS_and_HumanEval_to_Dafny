import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n') == '2\n'
    assert solve('5\n') == '5\n'
    assert solve('1\n') == '1\n'
    assert solve('2\n') == '2\n'
    assert solve('3\n') == '3\n'
    assert solve('6\n') == '1\n'
    assert solve('7\n') == '7\n'
    assert solve('8\n') == '2\n'
    assert solve('9\n') == '3\n'
    assert solve('1000000000000\n') == '1\n'
    assert solve('963201794869\n') == '963201794869\n'
    assert solve('902076349729\n') == '949777\n'
    assert solve('549755813888\n') == '2\n'
    assert solve('951069502319\n') == '1\n'
    assert solve('442654694329\n') == '1\n'
    assert solve('930881829259\n') == '930881829259\n'
    assert solve('974059904437\n') == '974059904437\n'
    assert solve('912943012301\n') == '912943012301\n'
    assert solve('934464422329\n') == '966677\n'
    assert solve('977592945289\n') == '988733\n'
    print('OK')

if __name__ == '__main__':
    main()
