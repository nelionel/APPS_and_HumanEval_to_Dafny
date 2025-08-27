import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 3\n') == '1 2 3\n'
    assert solve('8 2\n') == '2 6\n'
    assert solve('5 3\n') == '-1\n'
    assert solve('1 1\n') == '1\n'
    assert solve('1 2\n') == '-1\n'
    assert solve('2 1\n') == '2\n'
    assert solve('2 10000000000\n') == '-1\n'
    assert solve('5 1\n') == '5\n'
    assert solve('6 2\n') == '2 4\n'
    assert solve('24 2\n') == '8 16\n'
    assert solve('24 3\n') == '4 8 12\n'
    assert solve('24 4\n') == '2 4 6 12\n'
    assert solve('24 5\n') == '1 2 3 4 14\n'
    assert solve('479001600 2\n') == '159667200 319334400\n'
    assert solve('479001600 3\n') == '79833600 159667200 239500800\n'
    assert solve('479001600 4\n') == '47900160 95800320 143700480 191600640\n'
    assert solve('479001600 5\n') == '31933440 63866880 95800320 127733760 159667200\n'
    assert solve('479001600 6\n') == '22809600 45619200 68428800 91238400 114048000 136857600\n'
    assert solve('3000000021 1\n') == '3000000021\n'
    assert solve('3000000021 2\n') == '1000000007 2000000014\n'
    print('OK')

if __name__ == '__main__':
    main()
