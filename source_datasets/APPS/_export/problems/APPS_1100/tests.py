import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n') == '9\n'
    assert solve('3\n') == '1\n'
    assert solve('54321\n') == '2950553761\n'
    assert solve('4\n') == '4\n'
    assert solve('6\n') == '16\n'
    assert solve('7\n') == '25\n'
    assert solve('8\n') == '36\n'
    assert solve('9\n') == '49\n'
    assert solve('10\n') == '64\n'
    assert solve('54320\n') == '2950445124\n'
    assert solve('54319\n') == '2950336489\n'
    assert solve('54318\n') == '2950227856\n'
    assert solve('54317\n') == '2950119225\n'
    assert solve('54316\n') == '2950010596\n'
    assert solve('54315\n') == '2949901969\n'
    assert solve('54314\n') == '2949793344\n'
    assert solve('8153\n') == '66438801\n'
    assert solve('51689\n') == '2671545969\n'
    assert solve('16659\n') == '277455649\n'
    assert solve('47389\n') == '2245527769\n'
    print('OK')

if __name__ == '__main__':
    main()
