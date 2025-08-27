

METADATA = {}


def check(candidate):
    assert candidate(5, 3) == 7.5
    assert candidate(2, 2) == 2.0
    assert candidate(10, 8) == 40.0


from solution import triangle_area as __candidate

def main():
    check(__candidate)
    print('OK')

if __name__ == '__main__':
    main()
