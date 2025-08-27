import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1359257\n') == 'YES'
    assert solve('17851817\n') == 'NO'
    assert solve('1000000000\n') == 'YES'
    assert solve('17851818\n') == 'YES'
    assert solve('438734347\n') == 'YES'
    assert solve('43873430\n') == 'YES'
    assert solve('999999987\n') == 'YES'
    assert solve('27406117\n') == 'NO'
    assert solve('27404883\n') == 'NO'
    assert solve('27403649\n') == 'NO'
    assert solve('27402415\n') == 'NO'
    assert solve('27401181\n') == 'NO'
    assert solve('999999999\n') == 'YES'
    assert solve('999999244\n') == 'YES'
    assert solve('999129999\n') == 'YES'
    assert solve('17159199\n') == 'NO'
    assert solve('13606913\n') == 'NO'
    assert solve('14841529\n') == 'NO'
    assert solve('915968473\n') == 'YES'
    assert solve('980698615\n') == 'YES'
    print('OK')

if __name__ == '__main__':
    main()
