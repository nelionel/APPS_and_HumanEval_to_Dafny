import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2\nR1\n') == 'PRINT 1\nLEFT\nPRINT R\n'
    assert solve('2 1\nR1\n') == 'PRINT R\nRIGHT\nPRINT 1\n'
    assert solve('6 4\nGO?GO!\n') == 'RIGHT\nRIGHT\nPRINT !\nLEFT\nPRINT O\nLEFT\nPRINT G\nLEFT\nPRINT ?\nLEFT\nPRINT O\nLEFT\nPRINT G\n'
    assert solve('7 3\nME,YOU.\n') == 'LEFT\nLEFT\nPRINT M\nRIGHT\nPRINT E\nRIGHT\nPRINT ,\nRIGHT\nPRINT Y\nRIGHT\nPRINT O\nRIGHT\nPRINT U\nRIGHT\nPRINT .\n'
    assert solve('10 1\nEK5JQMS5QN\n') == 'PRINT E\nRIGHT\nPRINT K\nRIGHT\nPRINT 5\nRIGHT\nPRINT J\nRIGHT\nPRINT Q\nRIGHT\nPRINT M\nRIGHT\nPRINT S\nRIGHT\nPRINT 5\nRIGHT\nPRINT Q\nRIGHT\nPRINT N\n'
    assert solve('1 1\n!\n') == 'PRINT !\n'
    assert solve('15 3\n!..!?!,!,..,?!.\n') == 'LEFT\nLEFT\nPRINT !\nRIGHT\nPRINT .\nRIGHT\nPRINT .\nRIGHT\nPRINT !\nRIGHT\nPRINT ?\nRIGHT\nPRINT !\nRIGHT\nPRINT ,\nRIGHT\nPRINT !\nRIGHT\nPRINT ,\nRIGHT\nPRINT .\nRIGHT\nPRINT .\nRIGHT\nPRINT ,\nRIGHT\nPRINT ?\nRIGHT\nPRINT !\nRIGHT\nPRINT .\n'
    assert solve('2 1\nOA\n') == 'PRINT O\nRIGHT\nPRINT A\n'
    assert solve('2 2\nGW\n') == 'PRINT W\nLEFT\nPRINT G\n'
    assert solve('3 1\n.VP\n') == 'PRINT .\nRIGHT\nPRINT V\nRIGHT\nPRINT P\n'
    assert solve('3 2\nUD0\n') == 'RIGHT\nPRINT 0\nLEFT\nPRINT D\nLEFT\nPRINT U\n'
    assert solve('3 3\nMYE\n') == 'PRINT E\nLEFT\nPRINT Y\nLEFT\nPRINT M\n'
    assert solve('4 1\nC5EJ\n') == 'PRINT C\nRIGHT\nPRINT 5\nRIGHT\nPRINT E\nRIGHT\nPRINT J\n'
    assert solve('4 2\n5QSW\n') == 'LEFT\nPRINT 5\nRIGHT\nPRINT Q\nRIGHT\nPRINT S\nRIGHT\nPRINT W\n'
    assert solve('4 3\n!F3D\n') == 'RIGHT\nPRINT D\nLEFT\nPRINT 3\nLEFT\nPRINT F\nLEFT\nPRINT !\n'
    assert solve('4 4\nS!?Y\n') == 'PRINT Y\nLEFT\nPRINT ?\nLEFT\nPRINT !\nLEFT\nPRINT S\n'
    assert solve('5 1\nIP4!N\n') == 'PRINT I\nRIGHT\nPRINT P\nRIGHT\nPRINT 4\nRIGHT\nPRINT !\nRIGHT\nPRINT N\n'
    assert solve('5 2\nI7??5\n') == 'LEFT\nPRINT I\nRIGHT\nPRINT 7\nRIGHT\nPRINT ?\nRIGHT\nPRINT ?\nRIGHT\nPRINT 5\n'
    assert solve('5 3\nASNUW\n') == 'RIGHT\nRIGHT\nPRINT W\nLEFT\nPRINT U\nLEFT\nPRINT N\nLEFT\nPRINT S\nLEFT\nPRINT A\n'
    assert solve('5 4\n3?,4L\n') == 'RIGHT\nPRINT L\nLEFT\nPRINT 4\nLEFT\nPRINT ,\nLEFT\nPRINT ?\nLEFT\nPRINT 3\n'
    print('OK')

if __name__ == '__main__':
    main()
