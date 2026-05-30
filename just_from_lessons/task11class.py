import math


def h(n):
    m = 1
    m_list = []
    for i in range(2, int(n) + 1):
        if n % i == 0:
            m_list.append(i)
            if i * i != n:
                m_list.append(n // i)

    m_list.sort()
    if len(m_list) >= 5:
        m = 1
        for i in m_list[:5]:
            m = m * i
        return m
    else:
        return 0


results = []
for i in range(500000001, 10 ** 10):
    m_val = h(i)
    if 0 < m_val < i:
        results.append(m_val)
        if len(results) == 5:
            break
print(*results)