

METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate(0) == '0'
    assert candidate(3) == '0 1 2 3'
    assert candidate(10) == '0 1 2 3 4 5 6 7 8 9 10'

from solution import string_sequence as __candidate

def main():
    check(__candidate)
    print('OK')

if __name__ == '__main__':
    main()
