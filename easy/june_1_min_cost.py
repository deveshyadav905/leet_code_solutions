
"""
2144. Minimum Cost of Buying Candies With Discount
"""
"""
A shop is selling candies at a discount. For every \
    two candies sold, the shop gives a third candy for free.
The customer can choose any candy to take away for free \
    as long as the cost of the chosen candy is less than or equal to the minimum cost of the two candies bought.
For example, if there are 4 candies with costs\
    1, 2, 3, and 4, and the customer buys candies with costs 2 and 3, they can take the candy \
    with cost 1 for free, but not the candy with cost 4.
Given a 0-indexed integer array cost, where cost[i]\
    denotes the cost of the ith candy, return the minimum cost of buying all the candies.
"""
from typing import List

# Solution 1
class Solution:
    def minimumCost(self, cost: List[int]) -> int:
        cost = sorted(cost,reverse=True)
        min_cost = 0
        n = 3 #assume we have to purchase minimum 3 candies(2 at cost 1 for free)        
        for i in range(0,len(cost),n):
            """From ith index to n we got 3 cost but 3rd is free pop that by (n-1)
            and sum of  cost[i:i+n-1] retun (0,1) values sum that and added to min_cost
            """
            print(f"paid candies {cost[i:i+n-1]}") 
            min_cost += sum(cost[i:i+n-1])

        return min_cost
    """
    Using List Comprehension
    """
        # min_cost = [(sum(cost[i:i+n-1])) for i in range(0,len(cost),n)]
        # return sum(min_cost) 

    def solution2_mini_cost(self,cost: list[int])-> int:
        cost = sorted(cost,reverse=True)

        min_cost = []
        for i,v in enumerate(cost):
            if (i+1)%3==0:
                print(f"skiped free candy cost is {v}")
                continue
            else:
                min_cost.append(v)
        return (sum(min_cost))

if __name__ == "__main__":

    # cost =  [1,2,3,5,8,9,6]
    cost = [5,5]
    print(f"sol_1 is {Solution().minimumCost(cost)}")
    print(f"sol_2 is  {Solution().solution2_mini_cost(cost)}")
        

