import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1990 1\n') == '9190\n'
    assert solve('300 0\n') == '300\n'
    assert solve('1034 2\n') == '3104\n'
    assert solve('9090000078001234 6\n') == '9907000008001234\n'
    assert solve('1234 3\n') == '4123\n'
    assert solve('5 100\n') == '5\n'
    assert solve('1234 5\n') == '4312\n'
    assert solve('1234 6\n') == '4321\n'
    assert solve('9022 2\n') == '9220\n'
    assert solve('66838 4\n') == '86863\n'
    assert solve('39940894417248510 10\n') == '99984304417248510\n'
    assert solve('5314 4\n') == '5431\n'
    assert solve('1026 9\n') == '6210\n'
    assert solve('4529 8\n') == '9542\n'
    assert solve('83811284 3\n') == '88321184\n'
    assert solve('92153348 6\n') == '98215334\n'
    assert solve('5846059 3\n') == '8654059\n'
    assert solve('521325125110071928 4\n') == '552132125110071928\n'
    assert solve('39940894417248510 10\n') == '99984304417248510\n'
    assert solve('77172428736634377 29\n') == '87777764122363437\n'
    print('OK')

if __name__ == '__main__':
    main()
