import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\n') == '29'
    assert solve('8\n') == '92'
    assert solve('9\n') == '246'
    assert solve('10\n') == '582'
    assert solve('321\n') == '66715035255088'
    assert solve('624\n') == '7147161340917624'
    assert solve('666\n') == '11292070960994226'
    assert solve('700\n') == '16017044425409540'
    assert solve('776\n') == '33019955679376860'
    assert solve('777\n') == '33319741730082870'
    print('OK')

if __name__ == '__main__':
    main()
