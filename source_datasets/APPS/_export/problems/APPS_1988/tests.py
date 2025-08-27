import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n4\nabab\n6\nqwerty\n5\naaaaa\n6\nalaska\n9\nlfpbavjsm\n1\np\n') == 'abab\n1\nertyqw\n3\naaaaa\n1\naksala\n6\navjsmbpfl\n5\np\n1\n'
    assert solve('1\n440\ntcjbjlbtjfmvzdqutuwzvmgqrqtrvxwrdacxcowbmbwvwssihttgdsjntiawqavwspzmybakxmwpbcgaffpyhvjrulqsorkcuozvtdbkkmasxtemrrbhqnmkpgewwphdvcyhxmatrfjkesacujihmtyqtqcjfqhpsjhgzimegvkjylapylqprykvkjavlmipewlzqsfefjzecadsqmfutgnegngmwchqttcyklocfcyuhghvtygdbsxaoxkvtgdcnsqddzzakhgrribwxkuakxkjneasowsadprpcusmbevudorsmfdjynazzyflfystiksncdgnyvelnwhcpbpdcsavmzvcwmelcruhjqktlzymndlcfshsmyfqfqejlenesnzxjqnzmwvjkwhoorczwqsglslsgrtoqcekryyghxfmzixbyjgecnfk\n') == 'acujihmtyqtqcjfqhpsjhgzimegvkjylapylqprykvkjavlmipewlzqsfefjzecadsqmfutgnegngmwchqttcyklocfcyuhghvtygdbsxaoxkvtgdcnsqddzzakhgrribwxkuakxkjneasowsadprpcusmbevudorsmfdjynazzyflfystiksncdgnyvelnwhcpbpdcsavmzvcwmelcruhjqktlzymndlcfshsmyfqfqejlenesnzxjqnzmwvjkwhoorczwqsglslsgrtoqcekryyghxfmzixbyjgecnfktcjbjlbtjfmvzdqutuwzvmgqrqtrvxwrdacxcowbmbwvwssihttgdsjntiawqavwspzmybakxmwpbcgaffpyhvjrulqsorkcuozvtdbkkmasxtemrrbhqnmkpgewwphdvcyhxmatrfjkes\n143\n'
    assert solve('1\n9\njyiqoebcn\n') == 'bcneoqiyj\n7\n'
    assert solve('1\n9\nahqgpxbiw\n') == 'ahqgpxbiw\n1\n'
    assert solve('1\n7\nydyamrb\n') == 'amrbydy\n4\n'
    assert solve('1\n1\nk\n') == 'k\n1\n'
    assert solve('1\n9\nbejrrlbci\n') == 'bcilrrjeb\n7\n'
    assert solve('1\n3\nraq\n') == 'aqr\n2\n'
    assert solve('1\n369\nsssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssss\n') == 'sssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssss\n1\n'
    print('OK')

if __name__ == '__main__':
    main()
