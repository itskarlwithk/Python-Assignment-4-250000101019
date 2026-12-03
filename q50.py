from mypackage import math_ops, string_ops

print("Addition (10 + 25):", math_ops.add(10, 25))
print("Cube of 4:", math_ops.cube(4))

sample = "Python packages organize modules cleanly"
print("Uppercase:", string_ops.to_upper(sample))
print("Word count:", string_ops.word_count(sample))