import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('abab\nba\n') == '12'
    assert solve('defineintlonglong\nsignedmain\n') == '0'
    assert solve('rotator\nrotator\n') == '4'
    assert solve('cacdcdbbbb\nbdcaccdbbb\n') == '24'
    assert solve('f\np\n') == '0'
    assert solve('baabbaaaaa\nababa\n') == '120'
    assert solve('cbaabccadacadbaacbadddcdabcacdbbabccbbcbbcbbaadcabadcbdcadddccbbbbdacdbcbaddacaadbcddadbabbdbbacabdd\ncccdacdabbacbbcacdca\n') == '773806867'
    assert solve('tqlrrtidhfpgevosrsya\nysrsvgphitrrqtldfeoa\n') == '2'
    assert solve('d\nd\n') == '2'
    assert solve('ebkkiajfffiiifcgheijbcdafkcdckgdakhicebfgkeiffjbkdbgjeb\nebffigfbciadcdfdbiehgciiifakbekijfffjcakckgkhekejbkdgjb\n') == '12'
    assert solve('acacdddadaddcbbbbdacb\nbabbbcadddacacdaddbdc\n') == '64'
    assert solve('dadebcabefcbaffce\ncffbfcaddebabecae\n') == '2'
    assert solve('babbaaababbbbabbaaaababbbaabababbaabbaababbaaabaabbabaabbaababababbaabaaabaaaaababbaabaaaaabaabbabaaababbbb\nbbaabbbbabbbbaaaaaababbbabaaabbbbabababbbaabbbbbabaababbaabaaabaabbababababaaaaabaabbabaaabaaaaaaaaaaaaabbb\n') == '284471294'
    assert solve('yz\nzy\n') == '2'
    assert solve('eternalalexandersookeustzeouuanisafqaqautomaton\nnoiol\n') == '1920'
    print('OK')

if __name__ == '__main__':
    main()
