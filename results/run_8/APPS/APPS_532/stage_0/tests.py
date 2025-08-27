import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('zeus\n') == '18\n'
    assert solve('map\n') == '35\n'
    assert solve('ares\n') == '34\n'
    assert solve('l\n') == '11\n'
    assert solve('abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuv\n') == '99\n'
    assert solve('gngvi\n') == '44\n'
    assert solve('aaaaa\n') == '0\n'
    assert solve('a\n') == '0\n'
    assert solve('z\n') == '1\n'
    assert solve('vyadeehhikklnoqrs\n') == '28\n'
    assert solve('jjiihhhhgggfedcccbazyxx\n') == '21\n'
    assert solve('fyyptqqxuciqvwdewyppjdzur\n') == '117\n'
    assert solve('fqcnzmzmbobmancqcoalzmanaobpdse\n') == '368\n'
    assert solve('zzzzzaaaaaaazzzzzzaaaaaaazzzzzzaaaazzzza\n') == '8\n'
    assert solve('aucnwhfixuruefkypvrvnvznwtjgwlghoqtisbkhuwxmgzuljvqhmnwzisnsgjhivnjmbknptxatdkelhzkhsuxzrmlcpeoyukiy\n') == '644\n'
    assert solve('sssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssss\n') == '8\n'
    assert solve('nypjygrdtpzpigzyrisqeqfriwgwlengnezppgttgtndbrryjdl\n') == '421\n'
    assert solve('pnllnnmmmmoqqqqqrrtssssuuvtsrpopqoonllmonnnpppopnonoopooqpnopppqppqstuuuwwwwvxzxzzaa\n') == '84\n'
    assert solve('btaoahqgxnfsdmzsjxgvdwjukcvereqeskrdufqfqgzqfsftdqcthtkcnaipftcnco\n') == '666\n'
    assert solve('eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeerrrrrrrrrrrrrrrrwwwwwwwwww\n') == '22\n'
    print('OK')

if __name__ == '__main__':
    main()
