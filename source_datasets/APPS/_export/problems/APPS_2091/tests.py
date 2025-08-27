import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\na\nabcdfdcecba\nabbaxyzyx\ncodeforces\nacbba\n') == 'a\nabcdfdcba\nxyzyx\nc\nabba\n'
    assert solve('10\nu\nxqpczgnzazxyrvx\ncfjgfhxmzqmjgzzjthziuomldylspyfuxvjlgdc\nooydbldio\nyvaamavy\nrzjjebcgotjffuzr\nhtfkwvihzuwxczopzqujdnaorgxibjfcmlzntskawxhyoymwynitukttewfpajuph\nfactnjajntcaf\nywowyovhrgradhtrqkgurkjpudnrrqhmmwiaqicfxnoyejdsmmurusdzqgjjntocryhqsgr\nqq\n') == 'u\nxqx\ncfc\nooo\nyvaaavy\nrzjjzr\nhth\nfactnjajntcaf\nywowy\nqq\n'
    assert solve('1\nqjprjjjjrpjquiytxjjxtyiu\n') == 'qjprjjjjrpjq\n'
    assert solve('1\nzsrfqaaqfrszkgzgrxxrgzgk\n') == 'zsrfqaaqfrsz\n'
    assert solve('1\nabczdunbqlckfpyktalxycba\n') == 'abczcba\n'
    assert solve('1\ncaszenpxwt\n') == 'c\n'
    assert solve('1\ngsfhsddshfsgpxzaaffaazxp\n') == 'gsfhsddshfsg\n'
    print('OK')

if __name__ == '__main__':
    main()
