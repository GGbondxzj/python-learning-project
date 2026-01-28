"""
- 与 AND 多条件同时满足，则结果为True，否则是False
- 或 OR   多条件任意1个满足，则结果为True，否则是False
- 非 NOT  去反结果，True变成False或False变为True
"""

age = 19
print("5< age< 18 ? %s" % (age < 18 and age > 5))
print("5< age< 18 ? %s" % (age < 18 or age > 5))
print("age< 18 ? %s" % (not age <18))