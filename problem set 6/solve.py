import re

lines = open('mailbox.txt', encoding='utf-8', errors='ignore').read().splitlines()


def task1():
    res = set()
    for line in lines:
        if line.startswith('From:'):
            m = re.search(r'([^\s<@]+)@', line)
            if m:
                res.add(m.group(1))
    return sorted(res)


def task2():
    res = set()
    for line in lines:
        if line.startswith('Details:'):
            m = re.search(r'rev=(\d+)', line)
            if m:
                res.add(m.group(1))
    return sorted(res)


def task3():
    counts = []
    for line in lines:
        if line.startswith('From '):
            counts.append(0)
        if counts:
            counts[-1] += 1
    return [str(len(counts))] + [str(c) for c in counts]


def task4():
    res = set()
    for line in lines:
        if line.startswith('From:'):
            m = re.search(r'@([^\s>]+)', line)
            if m:
                res.add(m.group(1))
    return sorted(res)


tasks = {1: task1, 2: task2, 3: task3, 4: task4}

for n, task in tasks.items():
    result = '\n'.join(task()) + '\n'
    open('output_task' + str(n) + '.txt', 'w').write(result)
    open('output.txt', 'w').write(result)
