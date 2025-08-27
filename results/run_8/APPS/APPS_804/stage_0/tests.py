import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('yandex\n6\n') == '0\n'
    assert solve('yahoo\n5\n') == '1\n'
    assert solve('google\n7\n') == 'impossible\n'
    assert solve('a\n1\n') == '0\n'
    assert solve('z\n2\n') == 'impossible\n'
    assert solve('fwgfrwgkuwghfiruhewgirueguhergiqrbvgrgf\n26\n') == '14\n'
    assert solve('nfevghreuoghrueighoqghbnebvnejbvnbgneluqe\n26\n') == '12\n'
    assert solve('a\n3\n') == 'impossible\n'
    assert solve('smaxpqplaqqbxuqxalqmbmmgubbpspxhawbxsuqhhegpmmpebqmqpbbeplwaepxmsahuepuhuhwxeqmmlgqubuaxehwuwasgxpqmugbmuawuhwqlswllssueglbxepbmwgs\n1\n') == '0\n'
    assert solve('cuguccgcugcugucgggggcgcgucgucugcuuuccccuugccg\n4\n') == '1\n'
    assert solve('fcfccfcfccfcfcffcffffffcfccfccfcffccccfcffffccfccfcffcfcccccffcfffcccffcfccfffffcccfccffffffccfccccf\n20\n') == '18\n'
    assert solve('swmkwaruyv\n5\n') == '0\n'
    assert solve('tnbqpsuhkczmejirvyfdolxwga\n22\n') == '0\n'
    assert solve('abcde\n3\n') == '0\n'
    assert solve('abb\n1\n') == '0\n'
    assert solve('aaaa\n1\n') == '0\n'
    assert solve('abcde\n2\n') == '0\n'
    assert solve('yandex\n4\n') == '0\n'
    assert solve('aaabbbccc\n1\n') == '0\n'
    assert solve('abcd\n2\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
