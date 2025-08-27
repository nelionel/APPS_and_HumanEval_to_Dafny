import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == '1\n'
    assert solve('2\n') == '3\n'
    assert solve('3\n') == '10\n'
    assert solve('4\n') == '37\n'
    assert solve('5\n') == '151\n'
    assert solve('6\n') == '674\n'
    assert solve('7\n') == '3263\n'
    assert solve('8\n') == '17007\n'
    assert solve('9\n') == '94828\n'
    assert solve('10\n') == '562595\n'
    assert solve('42\n') == '738186543\n'
    assert solve('2000\n') == '323848720\n'
    assert solve('4000\n') == '341934157\n'
    assert solve('2345\n') == '832335061\n'
    assert solve('2500\n') == '544067513\n'
    assert solve('2780\n') == '951043097\n'
    assert solve('2999\n') == '634360769\n'
    assert solve('3000\n') == '949793998\n'
    assert solve('20\n') == '654959364\n'
    assert solve('76\n') == '130527569\n'
    print('OK')

if __name__ == '__main__':
    main()
