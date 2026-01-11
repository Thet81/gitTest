
def F(n):
	if n <=1:
		return n
	else:
		print(F(n-1) + F(n-2))
		return F(n-1) + F(n-2)

print(F(3))