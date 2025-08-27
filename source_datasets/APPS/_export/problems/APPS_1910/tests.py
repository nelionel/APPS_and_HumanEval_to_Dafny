import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n') == '24'
    assert solve('4\n') == '132'
    assert solve('5\n') == '672'
    assert solve('6\n') == '3264'
    assert solve('7\n') == '15360'
    assert solve('12\n') == '27525120'
    assert solve('15\n') == '2214592512'
    assert solve('28\n') == '280349076803813376'
    assert solve('29\n') == '1161928703861587968'
    assert solve('30\n') == '4809844402031689728'
    print('OK')

if __name__ == '__main__':
    main()
