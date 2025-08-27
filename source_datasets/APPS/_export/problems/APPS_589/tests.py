import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('AJ\n') == '81\n'
    assert solve('1?AA\n') == '100\n'
    assert solve('?\n') == '9\n'
    assert solve('7\n') == '1\n'
    assert solve('A\n') == '9\n'
    assert solve('BBB?\n') == '90\n'
    assert solve('BC??\n') == '8100\n'
    assert solve('CC\n') == '9\n'
    assert solve('CB?\n') == '810\n'
    assert solve('B??C?\n') == '81000\n'
    assert solve('C?\n') == '90\n'
    assert solve('BB?C?\n') == '8100\n'
    assert solve('B?\n') == '90\n'
    assert solve('?BCB?\n') == '8100\n'
    assert solve('?C\n') == '90\n'
    assert solve('??C?C\n') == '9000\n'
    assert solve('CB\n') == '81\n'
    assert solve('?BB\n') == '90\n'
    assert solve('BC?\n') == '810\n'
    assert solve('???2\n') == '900\n'
    print('OK')

if __name__ == '__main__':
    main()
