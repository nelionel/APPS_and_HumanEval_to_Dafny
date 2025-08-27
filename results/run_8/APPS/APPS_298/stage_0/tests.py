import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1\n') == 'YES\n'
    assert solve('10 4\n') == 'NO\n'
    assert solve('251656215122324104 164397544865601257\n') == 'YES\n'
    assert solve('963577813436662285 206326039287271924\n') == 'NO\n'
    assert solve('1000000000000000000 1\n') == 'NO\n'
    assert solve('253308697183523656 25332878317796706\n') == 'YES\n'
    assert solve('669038685745448997 501718093668307460\n') == 'YES\n'
    assert solve('116453141993601660 87060381463547965\n') == 'YES\n'
    assert solve('766959657 370931668\n') == 'NO\n'
    assert solve('255787422422806632 146884995820359999\n') == 'YES\n'
    assert solve('502007866464507926 71266379084204128\n') == 'YES\n'
    assert solve('257439908778973480 64157133126869976\n') == 'NO\n'
    assert solve('232709385 91708542\n') == 'NO\n'
    assert solve('252482458300407528 89907711721009125\n') == 'NO\n'
    assert solve('6 2\n') == 'YES\n'
    assert solve('6 3\n') == 'NO\n'
    assert solve('6 4\n') == 'YES\n'
    assert solve('6 5\n') == 'YES\n'
    assert solve('6 6\n') == 'YES\n'
    assert solve('258266151957056904 30153168463725364\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
