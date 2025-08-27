

METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate(3, 7) == 1
    assert candidate(10, 15) == 5
    assert candidate(49, 14) == 7
    assert candidate(144, 60) == 12

from solution import greatest_common_divisor as __candidate

def main():
    check(__candidate)
    print('OK')

if __name__ == '__main__':
    main()
