import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == '0\n'
    assert solve('10\n') == '4\n'
    assert solve('43670\n') == '21834\n'
    assert solve('4217\n') == '2108\n'
    assert solve('17879\n') == '8939\n'
    assert solve('31809\n') == '15904\n'
    assert solve('40873\n') == '20436\n'
    assert solve('77859\n') == '38929\n'
    assert solve('53022\n') == '26510\n'
    assert solve('79227\n') == '39613\n'
    assert solve('100000\n') == '49999\n'
    assert solve('82801\n') == '41400\n'
    assert solve('5188\n') == '2593\n'
    assert solve('86539\n') == '43269\n'
    assert solve('12802\n') == '6400\n'
    assert solve('20289\n') == '10144\n'
    assert solve('32866\n') == '16432\n'
    assert solve('33377\n') == '16688\n'
    assert solve('31775\n') == '15887\n'
    assert solve('60397\n') == '30198\n'
    print('OK')

if __name__ == '__main__':
    main()
