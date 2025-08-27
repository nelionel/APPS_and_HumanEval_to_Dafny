import importlib

def get_func():
    mod = importlib.import_module('solution')
    fn_name = 'twoSum'
    if hasattr(mod, fn_name):
        return getattr(mod, fn_name)
    if hasattr(mod, 'Solution'):
        obj = mod.Solution()
        if hasattr(obj, fn_name):
            return getattr(obj, fn_name)
    raise AttributeError(f'Function {fn_name} not found in solution module')

def main():
    fn = get_func()
    assert fn([2, 7, 11, 15], [9]) == [0, 1]
    assert fn([3, 2, 4], [6]) == [1, 2]
    assert fn([3, 3], [6]) == [0, 1]
    print('OK')

if __name__ == '__main__':
    main()
