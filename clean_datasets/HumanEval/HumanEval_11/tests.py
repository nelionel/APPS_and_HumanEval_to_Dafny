

METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate('111000', '101010') == '010010'
    assert candidate('1', '1') == '0'
    assert candidate('0101', '0000') == '0101'

from solution import string_xor as __candidate

def main():
    check(__candidate)
    print('OK')

if __name__ == '__main__':
    main()
