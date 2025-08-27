import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == 'O-|OO-OO\n'
    assert solve('13\n') == 'O-|OOO-O\nO-|O-OOO\n'
    assert solve('720\n') == 'O-|-OOOO\nO-|OO-OO\n-O|OO-OO\n'
    assert solve('0\n') == 'O-|-OOOO\n'
    assert solve('1\n') == 'O-|O-OOO\n'
    assert solve('3\n') == 'O-|OOO-O\n'
    assert solve('4\n') == 'O-|OOOO-\n'
    assert solve('5\n') == '-O|-OOOO\n'
    assert solve('6\n') == '-O|O-OOO\n'
    assert solve('637\n') == '-O|OO-OO\nO-|OOO-O\n-O|O-OOO\n'
    assert solve('7\n') == '-O|OO-OO\n'
    assert solve('8\n') == '-O|OOO-O\n'
    assert solve('9\n') == '-O|OOOO-\n'
    assert solve('10\n') == 'O-|-OOOO\nO-|O-OOO\n'
    assert solve('11\n') == 'O-|O-OOO\nO-|O-OOO\n'
    assert solve('100\n') == 'O-|-OOOO\nO-|-OOOO\nO-|O-OOO\n'
    assert solve('99\n') == '-O|OOOO-\n-O|OOOO-\n'
    assert solve('245\n') == '-O|-OOOO\nO-|OOOO-\nO-|OO-OO\n'
    assert solve('118\n') == '-O|OOO-O\nO-|O-OOO\nO-|O-OOO\n'
    assert solve('429\n') == '-O|OOOO-\nO-|OO-OO\nO-|OOOO-\n'
    print('OK')

if __name__ == '__main__':
    main()
