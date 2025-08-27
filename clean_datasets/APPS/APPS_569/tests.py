import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\naa\n') == '1\n'
    assert solve('4\nkoko\n') == '2\n'
    assert solve('5\nmurat\n') == '0\n'
    assert solve('6\nacbead\n') == '1\n'
    assert solve('7\ncdaadad\n') == '4\n'
    assert solve('25\npeoaicnbisdocqofsqdpgobpn\n') == '12\n'
    assert solve('25\ntcqpchnqskqjacruoaqilgebu\n') == '7\n'
    assert solve('13\naebaecedabbee\n') == '8\n'
    assert solve('27\naaaaaaaaaaaaaaaaaaaaaaaaaaa\n') == '-1\n'
    assert solve('10\nbababbdaee\n') == '6\n'
    assert solve('11\ndbadcdbdbca\n') == '7\n'
    assert solve('12\nacceaabddaaa\n') == '7\n'
    assert solve('13\nabddfbfaeecfa\n') == '7\n'
    assert solve('14\neeceecacdbcbbb\n') == '9\n'
    assert solve('15\ndcbceaaggabaheb\n') == '8\n'
    assert solve('16\nhgiegfbadgcicbhd\n') == '7\n'
    assert solve('17\nabhfibbdddfghgfdi\n') == '10\n'
    assert solve('26\nbbbbbabbaababaaabaaababbaa\n') == '24\n'
    assert solve('26\nahnxdnbfbcrirerssyzydihuee\n') == '11\n'
    assert solve('26\nhwqeqhkpxwulbsiwmnlfyhgknc\n') == '8\n'
    print('OK')

if __name__ == '__main__':
    main()
