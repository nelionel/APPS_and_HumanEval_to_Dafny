

METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate('') == 0
    assert candidate('x') == 1
    assert candidate('asdasnakj') == 9

from solution import strlen as __candidate

def main():
    check(__candidate)
    print('OK')

if __name__ == '__main__':
    main()
