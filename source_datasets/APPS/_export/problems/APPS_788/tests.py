import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('A221033\n') == '21\n'
    assert solve('A223635\n') == '22\n'
    assert solve('A232726\n') == '23\n'
    assert solve('A102210\n') == '25\n'
    assert solve('A231010\n') == '26\n'
    assert solve('A222222\n') == '13\n'
    assert solve('A555555\n') == '31\n'
    assert solve('A102222\n') == '19\n'
    assert solve('A234567\n') == '28\n'
    assert solve('A987654\n') == '40\n'
    assert solve('A101010\n') == '31\n'
    assert solve('A246810\n') == '31\n'
    assert solve('A210210\n') == '25\n'
    assert solve('A458922\n') == '31\n'
    assert solve('A999999\n') == '55\n'
    assert solve('A888888\n') == '49\n'
    assert solve('A232232\n') == '15\n'
    assert solve('A222210\n') == '19\n'
    assert solve('A710210\n') == '30\n'
    assert solve('A342987\n') == '34\n'
    print('OK')

if __name__ == '__main__':
    main()
