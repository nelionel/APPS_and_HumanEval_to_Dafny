import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('?01???\n') == '4\n'
    assert solve('?\n') == '2\n'
    assert solve('**12\n') == '0\n'
    assert solve('1\n') == '0\n'
    assert solve('?01*??****\n') == '4\n'
    assert solve('0\n') == '1\n'
    assert solve('2\n') == '0\n'
    assert solve('*\n') == '1\n'
    assert solve('0*\n') == '0\n'
    assert solve('0?\n') == '1\n'
    assert solve('01\n') == '0\n'
    assert solve('1*\n') == '1\n'
    assert solve('1?\n') == '1\n'
    assert solve('?1?\n') == '2\n'
    assert solve('12\n') == '0\n'
    assert solve('2*\n') == '0\n'
    assert solve('2?\n') == '0\n'
    assert solve('2??\n') == '0\n'
    assert solve('?2?\n') == '1\n'
    assert solve('?2*?2*??1*2**?2*1???*2???100?????*???*?*????0????2?*?*?1??1??*?01**2**1001??**??**??1*?*???00??**??*\n') == '147483634\n'
    print('OK')

if __name__ == '__main__':
    main()
