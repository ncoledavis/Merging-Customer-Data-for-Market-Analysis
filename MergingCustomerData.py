def mergeCustomerData(customerData1, m, customerData2, n):
    if m > 0 and n > 0:
        explanataion = (
            f"EXP: The arrays being merged are "
            f"{customerData1[:m]} and {customerData2[:n]}. "
        )
    elif n == 0 :
        explanataion = (
            f"EXP: Only one customer in customerData1 is being merged. "
            f"None are in customerData2"
            if m == 1 
            else f"EXP: customerData2 is empty, customerData1 is {customerData1[:m]}"
        )
    else:
        explanatation = (
            f"EXP: CustomerData1 is empty, customerData2 is {customerData2[:n]}"
        )

    i, j, k = m - 1, n - 1, m + n - 1

    while i >= 0 and j >= 0:
        if customerData1[i] > customerData2[j]:
            customerData1[k] = customerData1[i]
            i -= 1
        else:
            customerData1[k] = customerData2[j]
            j -= 1
        k -= 1

    while j >= 0:
        customerData1[k] = customerData2[j]
        j -= 1
        k -= 1
    return explanataion

data1 = [1, 2, 2, 0, 0, 0] 
m = 3
data2 = [2, 2, 3] 
n = 3

explanation = mergeCustomerData(data1, m, data2, n)
print(explanation)
print(data1)