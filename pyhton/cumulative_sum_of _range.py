previous_num = 0
for i in range(11):
    current_num = i
    add = current_num + previous_num
    print(f"Current number is {current_num} previous_num is: {previous_num} sum: {add}")
    # The key idea is to update previous_num at the end of the loop body, after you've used it, not at the start.
    previous_num = current_num
