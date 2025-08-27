import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n2\n3\n') == '9\n'
    assert solve('2\n10\n3\n') == '60\n'
    assert solve('1\n1\n1\n') == '3\n'
    assert solve('1\n2\n1\n') == '4\n'
    assert solve('10\n10\n10\n') == '1000\n'
    assert solve('5\n1\n3\n') == '20\n'
    assert solve('3\n1\n5\n') == '20\n'
    assert solve('6\n7\n1\n') == '48\n'
    assert solve('1\n8\n3\n') == '27\n'
    assert solve('9\n7\n2\n') == '126\n'
    assert solve('1\n1\n10\n') == '20\n'
    assert solve('9\n1\n1\n') == '18\n'
    assert solve('10\n5\n6\n') == '300\n'
    assert solve('8\n9\n7\n') == '504\n'
    assert solve('4\n2\n10\n') == '80\n'
    assert solve('2\n8\n3\n') == '48\n'
    assert solve('3\n5\n7\n') == '105\n'
    assert solve('1\n10\n1\n') == '12\n'
    assert solve('2\n2\n2\n') == '8\n'
    assert solve('5\n6\n1\n') == '35\n'
    print('OK')

if __name__ == '__main__':
    main()
