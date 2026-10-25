
#######   THIS IS COOL!  #######
def collatz_conjecture(n):
    results = []
    if n > 1:
        while n != 1:
            if n % 2 == 0:
                n = n / 2
                results.append(n)
            else:
                n = 3 * n + 1
                results.append(n)
    return len(results)
