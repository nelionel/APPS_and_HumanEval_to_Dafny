import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('CODEWAITFORITFORCES\n') == 'YES\n'
    assert solve('BOTTOMCODER\n') == 'NO\n'
    assert solve('DECODEFORCES\n') == 'YES\n'
    assert solve('DOGEFORCES\n') == 'NO\n'
    assert solve('ABACABA\n') == 'NO\n'
    assert solve('CODEFORCE\n') == 'NO\n'
    assert solve('C\n') == 'NO\n'
    assert solve('NQTSMZEBLY\n') == 'NO\n'
    assert solve('CODEFZORCES\n') == 'YES\n'
    assert solve('EDYKHVZCNTLJUUOQGHPTIOETQNFLLWEKZOHIUAXELGECABVSBIBGQODQXVYFKBYJWTGBYHVSSNTINKWSINWSMALUSIWNJMTCOOVF\n') == 'NO\n'
    assert solve('OCECFDSRDE\n') == 'NO\n'
    assert solve('MDBUWCZFFZKFMJTTJFXRHTGRPREORKDVUXOEMFYSOMSQGHUKGYCRCVJTNDLFDEWFS\n') == 'NO\n'
    assert solve('CODEFYTORCHES\n') == 'NO\n'
    assert solve('BCODEFORCES\n') == 'YES\n'
    assert solve('CVODEFORCES\n') == 'YES\n'
    assert solve('COAKDEFORCES\n') == 'YES\n'
    assert solve('CODFMWEFORCES\n') == 'YES\n'
    assert solve('CODEVCSYRFORCES\n') == 'YES\n'
    assert solve('CODEFXHHPWCVQORCES\n') == 'YES\n'
    assert solve('CODEFORQWUFJLOFFXTXRCES\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
