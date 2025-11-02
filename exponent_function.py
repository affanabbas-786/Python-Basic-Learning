
def raise_to_power(base_num, power_num):
    result = 1
    for index in range(power_num):
        result = result * base_num
    return result

print(raise_to_power(3, 4))
print(raise_to_power(1, 4))
print(raise_to_power(2, 4))
print(raise_to_power(34, 4))
print(raise_to_power(7, 4))
print(raise_to_power(4, 4))
print(raise_to_power(3, 1))
