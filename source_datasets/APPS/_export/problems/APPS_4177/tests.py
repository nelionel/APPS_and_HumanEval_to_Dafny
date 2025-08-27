import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('sardine\n') == 'xxxxxxx\n'
    assert solve('xxxx\n') == 'xxxx\n'
    assert solve('gone\n') == 'xxxx\n'
    assert solve('x\n') == 'x\n'
    assert solve('a\n') == 'x\n'
    assert solve('z\n') == 'x\n'
    assert solve('abcdefghijklmnopqrstuvwxyz\n') == 'xxxxxxxxxxxxxxxxxxxxxxxxxx\n'
    assert solve('i\n') == 'x\n'
    assert solve('lhepcdattcowmqbch\n') == 'xxxxxxxxxxxxxxxxx\n'
    assert solve('bnwvfdrsujwoqplribdfbepsclazsnjiljxwckzgagygeepfaplivyrxvcnrplqiahoccdnqxlwnvmauceaquerkantpjcno\n') == 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'
    assert solve('kvtvweokpottycaeeyfthzfvsgckwjmgqadfekjfitnsieylhumxjjezqvidkxjpywokrnzxxwraamuimhmrjwqeyvjvyjjzsxxf\n') == 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'
    assert solve('qvssniprlkdntynymqcjoxpttvplhodrlkpqwtnkdfkgmokodexzspghvslwqrerrsiasriutrrmcscjbfbsnamhrjhhjtydfjsj\n') == 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'
    assert solve('xfvvxmxxdxxhtcpjx\n') == 'xxxxxxxxxxxxxxxxx\n'
    assert solve('rixulhoxxmutffxmsiaktsxxlfeuxxfdxodjoxrxnhhmxdnugxxvxqcwcpaqemmglpvodohnxkxofqxttikhltngxaxtvgxca\n') == 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'
    assert solve('fjxsknxixxknrgbiwwmktdhxgxupxmxxailocxnmfrjjzxcptwxxqcfakxuxpjxusxxnjxgxqxaxbsuiomkxabxqytvxooxyajxx\n') == 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'
    assert solve('xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n') == 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'
    assert solve('xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n') == 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'
    print('OK')

if __name__ == '__main__':
    main()
