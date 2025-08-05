def lucas_sequence(n):
    sequence = []
    a , b = 2 , 1
    for i in range(n):
        sequence.append(a)
        a , b = b , a + b
    return sequence

print("                  Lucan Sequence Generator                  ")
print("------------------------------------------------------------")

n = int(input("\nEnter how many lucas numbers do you want?: "))
print("Lucas Sequence: ",lucas_sequence(n))



