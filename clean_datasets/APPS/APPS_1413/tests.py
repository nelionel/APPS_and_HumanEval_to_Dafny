import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1234\n') == '6'
    assert solve('4\n2244\n') == '10'
    assert solve('1\n3\n') == '0'
    assert solve('1\n6\n') == '1'
    assert solve('10\n9572683145\n') == '24'
    assert solve('2\n13\n') == '0'
    assert solve('2\n18\n') == '2'
    assert solve('2\n81\n') == '1'
    assert solve('2\n68\n') == '3'
    assert solve('3\n111\n') == '0'
    assert solve('3\n112\n') == '3'
    assert solve('3\n121\n') == '2'
    assert solve('3\n122\n') == '5'
    assert solve('3\n211\n') == '1'
    assert solve('3\n212\n') == '4'
    assert solve('3\n221\n') == '3'
    assert solve('3\n222\n') == '6'
    assert solve('39\n263254663359864483324578786753512345165\n') == '327'
    print('OK')

if __name__ == '__main__':
    main()
