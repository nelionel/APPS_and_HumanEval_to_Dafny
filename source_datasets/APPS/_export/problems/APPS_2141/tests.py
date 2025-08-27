import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n') == 'WBW\nBWB\nWBW\n'
    assert solve('4\n') == 'WBWB\nBWBW\nWBWB\nBWBW\n'
    assert solve('13\n') == 'WBWBWBWBWBWBW\nBWBWBWBWBWBWB\nWBWBWBWBWBWBW\nBWBWBWBWBWBWB\nWBWBWBWBWBWBW\nBWBWBWBWBWBWB\nWBWBWBWBWBWBW\nBWBWBWBWBWBWB\nWBWBWBWBWBWBW\nBWBWBWBWBWBWB\nWBWBWBWBWBWBW\nBWBWBWBWBWBWB\nWBWBWBWBWBWBW\n'
    assert solve('6\n') == 'WBWBWB\nBWBWBW\nWBWBWB\nBWBWBW\nWBWBWB\nBWBWBW\n'
    assert solve('5\n') == 'WBWBW\nBWBWB\nWBWBW\nBWBWB\nWBWBW\n'
    assert solve('10\n') == 'WBWBWBWBWB\nBWBWBWBWBW\nWBWBWBWBWB\nBWBWBWBWBW\nWBWBWBWBWB\nBWBWBWBWBW\nWBWBWBWBWB\nBWBWBWBWBW\nWBWBWBWBWB\nBWBWBWBWBW\n'
    assert solve('7\n') == 'WBWBWBW\nBWBWBWB\nWBWBWBW\nBWBWBWB\nWBWBWBW\nBWBWBWB\nWBWBWBW\n'
    print('OK')

if __name__ == '__main__':
    main()
