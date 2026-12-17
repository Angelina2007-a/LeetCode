class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        product = 1
        summ = 0
        while  n>0 :
            num=n%10
            product *= num
            summ += num
            n //=10
        result = product-summ
        return result
        
        
