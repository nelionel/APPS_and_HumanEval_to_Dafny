import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 5\nab a\ncc c\nca a\nee c\nff d\n') == '4\n'
    assert solve('2 8\naf e\ndc d\ncc f\nbc b\nda b\neb a\nbb b\nff c\n') == '1\n'
    assert solve('6 2\nbb a\nba a\n') == '0\n'
    assert solve('2 5\nfe b\nbb a\naf b\nfd b\nbf c\n') == '1\n'
    assert solve('3 4\neb b\nbd a\ncd d\nbb b\n') == '2\n'
    assert solve('3 36\nab b\nbb a\naf c\nbd b\ncd a\nff c\nce a\nae a\ncb a\nba a\nad d\ndb a\nbf a\nbe a\ncc b\ndc a\nbc a\nca e\naa e\nec b\nac e\ned b\ndf d\nfa b\nea a\nef b\nee a\nda c\ncf a\nfe d\ndd f\nde a\neb f\nfd a\nfc a\nfb a\n') == '86\n'
    assert solve('4 20\naf a\nad a\nac a\nbe a\nbc a\naa a\nab a\nbb a\neb a\nbd a\nbf a\ndc a\nea a\ncf a\ncd a\ncb a\nee a\nca a\nba a\nce a\n') == '500\n'
    assert solve('6 4\nca a\nbe f\nad a\ncf a\n') == '3\n'
    assert solve('2 15\nbc c\nbd a\nab b\nca a\ndf b\naa c\nae b\nac c\ncd a\nba e\nad d\nbb d\ned a\nfa a\nbf b\n') == '5\n'
    assert solve('2 36\nad a\nae f\nac a\naa a\ncb b\nde e\nbe a\nea d\ncd b\nab a\nbf a\nba d\ncc c\ndc a\naf a\nca e\nda c\nbb c\nee b\nbd a\ned b\ndf b\nfd c\ndb d\nbc a\ncf d\nff d\ndd a\neb c\nce a\nfa c\nfe b\nec c\nef b\nfb a\nfc a\n') == '14\n'
    assert solve('3 20\nca a\nbf d\nac a\nad b\neb a\naf a\nbe c\nbd a\ncb a\ncd c\nce b\nbc c\nbb a\ndd f\ndc e\ncf e\nfc e\naa d\nba c\nae d\n') == '29\n'
    assert solve('4 35\nae f\nad d\naa a\neb d\nfb a\nce b\naf c\nfe c\nca a\nab a\nbd d\nbc a\nbe a\nbb f\nba c\ncb a\ncd a\nac c\ncc b\nbf b\ndb a\nfa a\ned b\nea a\nee d\nec a\ncf d\ndd a\nfc a\ndf a\nff a\ndc b\nef d\nde e\nda b\n') == '529\n'
    assert solve('5 10\nba a\nbb c\nad a\nac c\nbc b\nfa b\nab b\nbe a\nbf a\naa b\n') == '184\n'
    assert solve('5 20\nbd a\nac a\nad a\ncc a\naf a\nbe a\nbb a\ncb a\nca a\nab a\nbc a\nae a\ndb a\naa a\nbf a\nde a\nba a\ncf a\nda a\ned a\n') == '4320\n'
    assert solve('5 20\naf f\nae f\naa f\nbd f\nfc f\ndd f\nba f\nac f\nbe f\neb f\nad f\ncb f\nce f\ncf f\nbc f\nca f\nde f\nab f\nbf f\ncc f\n') == '0\n'
    assert solve('5 36\nac a\ncc c\nae f\nca a\nba a\nbe c\ndc e\nbc a\naa a\nad d\naf b\ncd c\ndf c\nbf b\nfb e\nef a\nbb b\nbd a\nce b\nab b\ndb c\nda b\ncf d\nfd c\nfa a\ncb c\nfe a\nea a\nfc e\ndd d\nde a\neb a\nec a\ned d\nee c\nff a\n') == '2694\n'
    assert solve('6 1\nbf a\n') == '0\n'
    assert solve('6 5\naa b\nad d\nba b\ndc d\nac a\n') == '1\n'
    assert solve('6 15\nad b\ncb b\naf b\nae c\nbc e\nbd a\nac a\nda b\nab c\ncc d\nce f\ndc b\nca a\nba c\nbb a\n') == '744\n'
    assert solve('6 15\naf a\nae a\nbc a\ncc a\nbe a\nff a\nab a\nbd a\nce a\nad a\ndb a\nee a\nba a\nda a\naa a\n') == '9375\n'
    print('OK')

if __name__ == '__main__':
    main()
