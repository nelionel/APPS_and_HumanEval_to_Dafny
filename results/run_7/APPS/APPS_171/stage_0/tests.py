import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('abacaba\n') == 'Too weak\n'
    assert solve('X12345\n') == 'Too weak\n'
    assert solve('CONTEST_is_STARTED!!11\n') == 'Correct\n'
    assert solve('1zA__\n') == 'Correct\n'
    assert solve('1zA_\n') == 'Too weak\n'
    assert solve('zA___\n') == 'Too weak\n'
    assert solve('1A___\n') == 'Too weak\n'
    assert solve('z1___\n') == 'Too weak\n'
    assert solve('0\n') == 'Too weak\n'
    assert solve('_\n') == 'Too weak\n'
    assert solve('a\n') == 'Too weak\n'
    assert solve('D\n') == 'Too weak\n'
    assert solve('_\n') == 'Too weak\n'
    assert solve('?\n') == 'Too weak\n'
    assert solve('?\n') == 'Too weak\n'
    assert solve('._,.!.,...?_,!.\n') == 'Too weak\n'
    assert solve('!_?_,?,?.,.,_!!!.!,.__,?!!,_!,?_,!??,?!..._!?_,?_!,?_.,._,,_.,.\n') == 'Too weak\n'
    assert solve('?..!.,,?,__.,...????_???__!,?...?.,,,,___!,.!,_,,_,??!_?_,!!?_!_??.?,.!!?_?_.,!\n') == 'Too weak\n'
    assert solve('XZX\n') == 'Too weak\n'
    assert solve('R\n') == 'Too weak\n'
    print('OK')

if __name__ == '__main__':
    main()
