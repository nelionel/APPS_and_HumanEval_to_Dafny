

METADATA = {}


def check(candidate):
    assert candidate('') == True
    assert candidate('aba') == True
    assert candidate('aaaaa') == True
    assert candidate('zbcd') == False
    assert candidate('xywyx') == True
    assert candidate('xywyz') == False
    assert candidate('xywzx') == False


from solution import is_palindrome as __candidate

def main():
    check(__candidate)
    print('OK')

if __name__ == '__main__':
    main()
