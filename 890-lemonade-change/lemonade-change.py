class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        five_dollars=0
        ten_dollars=0
        twenty_dollars=0
        total=five_dollars+ten_dollars
        balance=0
        for i in range(len(bills)):
            if bills[i]==5:
                    five_dollars=five_dollars+1
            elif bills[i]==10 and five_dollars>0:
                    ten_dollars=ten_dollars+1
                    five_dollars=five_dollars-1
            elif bills[i]==20:
                if ten_dollars>=1 and five_dollars>=1:
                    ten_dollars=ten_dollars-1
                    five_dollars=five_dollars-1
                    twenty_dollars=twenty_dollars+1
                elif five_dollars>=3:
                    twenty_dollars=twenty_dollars+1
                    five_dollars=five_dollars-3
                else:
                    return False
            else:
                return False 
        return True
                

