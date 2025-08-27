import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\naaaza\n') == '2\n'
    assert solve('6\ncbaabc\n') == '0\n'
    assert solve('9\nicpcsguru\n') == '30\n'
    assert solve('50\nfhakqhdhrgfjruxndgfhdvcxhsrjfgdhsyrhfjcbfgdvrtdysf\n') == '482\n'
    assert solve('100\nzzzzzxxxyyyytttttssssssggggdddddjjjjjkkksssssjjjjrdddzzzzxxxxaaaaarrryjjjjddderehhhqazzzzzgdgseryydr\n') == '1995\n'
    assert solve('2\ngg\n') == '0\n'
    assert solve('2\nzg\n') == '1\n'
    assert solve('5\nababa\n') == '0\n'
    assert solve('10\ndtottttotd\n') == '0\n'
    assert solve('11\nsssssssssss\n') == '0\n'
    assert solve('100\nrxxxrrxrxxxxxrrrrrxxxxrrrrxrxxrxxrxrxrrrxrrxrrxrxxxrxrrxrrxrxrxxxxxrxxxxrrrxrxxrxxrxxxrrrrrxrrxrrxrr\n') == '214\n'
    assert solve('500\npqmpmpqmppqqmmmqppqmpqqmmmppmmqmqmqpqmmpmmpmqpmqpppmppmqqmmmpmqqqppqpmpqpmppppqqqqpmppqppqpqmpmpmqqmmpmqmmpqqmqpmqpmpmqpmpmmqppmqmpqmmmmmmpmmqmmqmmqqmmqqpmppqmppmpppmmmmppmmpqqqqmppqqqqqmpqpmpqmmpqmqpqpmmqqqqpmqqqppmmppmppppppmmpmqpmqmpmqmmpqqmqqmpqppqpmqqmpqqmpmmmpqmqmqmpqmpppqqmqmpmqmmpqmpqqmmqqpqpqmmmqmmpmpmmpmqmpqpqpmppqqmpmpppmqpppmmpqpqqpqpmqmppmpqmpqmqpppqmpqppmmqmppmppqpmqpmmppqmpmmmqqmqqmmppppmpmqqqppqmmqpmppqppmmqpqpqqmmqmqpmqmqmqqqppmpqqmpmpqqpmmqqmpqppmmpqpqqmpqqmmpmmqpppmqmppqpmmmqm\n') == '3057\n'
    print('OK')

if __name__ == '__main__':
    main()
