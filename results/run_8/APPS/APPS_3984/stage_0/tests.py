import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('abba\n') == 'Mike\nAnn\nAnn\nMike\n'
    assert solve('cba\n') == 'Mike\nMike\nMike\n'
    assert solve('abacaba\n') == 'Mike\nAnn\nMike\nAnn\nMike\nAnn\nMike\n'
    assert solve('a\n') == 'Mike\n'
    assert solve('abacabadabacabaeabacabadabacaba\n') == 'Mike\nAnn\nMike\nAnn\nMike\nAnn\nMike\nAnn\nMike\nAnn\nMike\nAnn\nMike\nAnn\nMike\nAnn\nMike\nAnn\nMike\nAnn\nMike\nAnn\nMike\nAnn\nMike\nAnn\nMike\nAnn\nMike\nAnn\nMike\n'
    assert solve('abcdefghijklmnopqrstuvwxyz\n') == 'Mike\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\n'
    assert solve('dequudpveoozswafkmdadrxtnmagtpcdqzhxkitrbqytichoswltzzasfoeqktomxlypvhjyjnjymvlrvglvyursfm\n') == 'Mike\nAnn\nAnn\nAnn\nAnn\nMike\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nMike\nAnn\nAnn\nAnn\nAnn\nMike\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nMike\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nMike\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\n'
    assert solve('bt\n') == 'Mike\nAnn\n'
    assert solve('ctjfjfilqa\n') == 'Mike\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nMike\n'
    assert solve('ww\n') == 'Mike\nMike\n'
    assert solve('nsfsgfs\n') == 'Mike\nAnn\nMike\nAnn\nAnn\nMike\nAnn\n'
    assert solve('igiggr\n') == 'Mike\nMike\nAnn\nMike\nMike\nAnn\n'
    assert solve('aabdbddcaabbcccabcbadadbbcddcbbdbbaadcbcdabdccbadbacdbbdcdbbccacca\n') == 'Mike\nMike\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nMike\nMike\nAnn\nAnn\nAnn\nAnn\nAnn\nMike\nAnn\nAnn\nAnn\nMike\nAnn\nMike\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nMike\nMike\nAnn\nAnn\nAnn\nAnn\nAnn\nMike\nAnn\nAnn\nAnn\nAnn\nAnn\nMike\nAnn\nAnn\nMike\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nMike\nAnn\nAnn\nMike\n'
    assert solve('lbkgircdbr\n') == 'Mike\nMike\nAnn\nAnn\nAnn\nAnn\nAnn\nAnn\nMike\nAnn\n'
    assert solve('zhh\n') == 'Mike\nMike\nMike\n'
    assert solve('qrwrere\n') == 'Mike\nAnn\nAnn\nAnn\nMike\nAnn\nMike\n'
    assert solve('aaab\n') == 'Mike\nMike\nMike\nAnn\n'
    assert solve('dyqyq\n') == 'Mike\nAnn\nAnn\nAnn\nAnn\n'
    assert solve('okdudu\n') == 'Mike\nMike\nMike\nAnn\nMike\nAnn\n'
    assert solve('aaaa\n') == 'Mike\nMike\nMike\nMike\n'
    print('OK')

if __name__ == '__main__':
    main()
