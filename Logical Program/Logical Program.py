import random

inp = [0,1,2,3,4,5,6,7,8,9]

print(inp)
# l1=inp.split()     #[my(0)  name(1)  is(2)  abc(3)]
#l1.reverse()      # [abc(0)   is(1)   name(2)  my(3)]    l1=l1[::-1]
# print(l1)

for i in inp:
    random.shuffle(inp)
    out = ' '.join(l1)
    print(out)
