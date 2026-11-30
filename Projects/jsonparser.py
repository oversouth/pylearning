def parse(path):
    file = open(path)
    string = file.read()
    file.close()
    result = dict()
    key_idx_1 = -1
    last_value = 0
    while True:
        key_idx_1 = string.find('"', max(key_idx_1 + 1, last_value))
        if key_idx_1 == -1:
            break
        key_idx_2 = string.find('"', key_idx_1 + 1)
        if key_idx_2 == -1:
            break
        key = string[key_idx_1 + 1:key_idx_2]
        double_dot = string.find(':', key_idx_2 + 1)
        if double_dot == -1:
            break
        idx = double_dot + 1
        while idx < len(string) and string[idx] == " ":
            idx += 1
        if idx < len(string) and string[idx] == "[":
            break
        comma_idx = string.find(",", idx)
        if comma_idx == -1:
            brace_idx = string.find("}", idx)
            if brace_idx == -1:
                break
            value = string[idx:brace_idx].strip()
            last_value = brace_idx
        else:
            value = string[idx:comma_idx].strip()
            last_value = comma_idx
        print(key, value)
        if '"' in value:
            value = value.replace('"', "")
        else:
            try:
                value = int(value)
            except ValueError:
                pass
        result[key] = value
        if comma_idx == -1:
            break
    return result
print(parse("data.json"))