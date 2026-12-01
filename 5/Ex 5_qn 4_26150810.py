num = [x for x in range(0, 51)]
print(num)

num_even =  [x for x in range(0, 51) if x%2==0]
print(num_even)

prices = [250, 799, 1200, 450, 999, 1500, 350, 2000]

pri_ab_1000 = [x for x in prices if x > 1000]
print(pri_ab_1000)

pri_af_10 = [x*0.9 for x in prices]
print(pri_af_10)
