def invert_dict(d: dict) -> dict:
    return {
        v: [k for k, val in d.items() if val == v]
        for v in set(d.values())
    }

data = {
    'apple':  'fruit',
    'banana': 'fruit',
    'carrot': 'vegetable',
    'orange': 'fruit',
    'broccoli': 'vegetable',
    'salmon': 'fish',
}

print(invert_dict(data))