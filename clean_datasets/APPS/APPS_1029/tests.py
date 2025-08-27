import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('9555\n') == '4'
    assert solve('10000000005\n') == '2'
    assert solve('800101\n') == '3'
    assert solve('45\n') == '1'
    assert solve('1000000000000001223300003342220044555\n') == '17'
    assert solve('19992000\n') == '1'
    assert solve('310200\n') == '2'
    assert solve('63100605000394089000505000600600062000170273350000\n') == '21'
    assert solve('20900000000090009000070069000026000000000000020008\n') == '10'
    assert solve('60000000000000000000000000000000000000000000000000\n') == '1'
    assert solve('7\n') == '1'
    assert solve('6944262915652659458125599978116114458736683259866511789545994938161622536342972115877623999684282136\n') == '99'
    assert solve('45000\n') == '1'
    assert solve('10\n') == '1'
    assert solve('1\n') == '1'
    assert solve('456\n') == '2'
    assert solve('542\n') == '3'
    assert solve('54000\n') == '1'
    assert solve('999\n') == '3'
    assert solve('11\n') == '2'
    print('OK')

if __name__ == '__main__':
    main()
