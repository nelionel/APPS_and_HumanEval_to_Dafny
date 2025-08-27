import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\n') == '3\n'
    assert solve('2\n') == '0\n'
    assert solve('1729\n') == '294867501\n'
    assert solve('1\n') == '0\n'
    assert solve('3\n') == '1\n'
    assert solve('4\n') == '1\n'
    assert solve('5\n') == '1\n'
    assert solve('6\n') == '2\n'
    assert solve('2000\n') == '883312678\n'
    assert solve('522\n') == '272885863\n'
    assert solve('575\n') == '51780751\n'
    assert solve('426\n') == '801406545\n'
    assert solve('1445\n') == '157799856\n'
    assert solve('772\n') == '303837851\n'
    assert solve('81\n') == '645642280\n'
    assert solve('1447\n') == '185357934\n'
    assert solve('629\n') == '76918006\n'
    assert solve('1497\n') == '661810862\n'
    assert solve('1202\n') == '751905815\n'
    print('OK')

if __name__ == '__main__':
    main()
