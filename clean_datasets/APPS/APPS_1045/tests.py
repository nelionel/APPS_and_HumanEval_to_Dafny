import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == '1\n'
    assert solve('25\n') == '4\n'
    assert solve('2\n') == '1\n'
    assert solve('4115\n') == '28\n'
    assert solve('9894\n') == '38\n'
    assert solve('7969\n') == '35\n'
    assert solve('6560\n') == '33\n'
    assert solve('4\n') == '2\n'
    assert solve('3\n') == '1\n'
    assert solve('5\n') == '2\n'
    assert solve('19\n') == '3\n'
    assert solve('20\n') == '4\n'
    assert solve('9880\n') == '38\n'
    assert solve('9879\n') == '37\n'
    assert solve('7770\n') == '35\n'
    assert solve('7769\n') == '34\n'
    assert solve('2925\n') == '25\n'
    assert solve('220\n') == '10\n'
    assert solve('219\n') == '9\n'
    assert solve('3046\n') == '25\n'
    print('OK')

if __name__ == '__main__':
    main()
