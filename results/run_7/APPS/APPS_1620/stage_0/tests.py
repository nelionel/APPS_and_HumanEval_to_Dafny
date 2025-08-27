import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == 'aa\n'
    assert solve('3\n') == 'aab\n'
    assert solve('38\n') == 'aabbaabbaabbaabbaabbaabbaabbaabbaabbaa\n'
    assert solve('47\n') == 'aabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaab\n'
    assert solve('59\n') == 'aabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaab\n'
    assert solve('67\n') == 'aabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaab\n'
    assert solve('77\n') == 'aabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabba\n'
    assert solve('89\n') == 'aabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabba\n'
    assert solve('98\n') == 'aabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaa\n'
    assert solve('109\n') == 'aabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabba\n'
    assert solve('117\n') == 'aabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabbaabba\n'
    assert solve('1\n') == 'a\n'
    assert solve('6\n') == 'aabbaa\n'
    assert solve('4\n') == 'aabb\n'
    print('OK')

if __name__ == '__main__':
    main()
