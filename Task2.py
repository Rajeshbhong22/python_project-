'''Example:- The current population of a town is 10000. 
The population of the town is increasing at the rate of 10% per year.
 You have to write a program to find out the population at the end of each of the last 10 years.
'''
# curr_pop = 10000 

# for i in range(10, 0, -1):
#     print( [i, curr_pop])
#     curr_pop=curr_pop//1.1
    

'''Example:- Find sum of below sequence till given n value
1/1! + 2/2! + 3/3! + ... + n/n!
'''

# n= int(input("Enter the n value :"))
# result=0
# fact = 1
# for i in range(1, n+1):
#     fact = fact *i
#     result= result + i/fact
# print(result)


'''Patterns:
Example:-
*
**
***
'''

# for i in range(1, 4):
#     for j in range(1,i+1):
#         print("*", end="")
#     print()


'''Example:-
1
121
12321
1234321
'''

n = 4

for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end="")
    
    for j in range(i-1,0,-1):
        print(j,  end ="")
    print()