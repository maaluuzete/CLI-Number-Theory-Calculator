def get_gcd(a: int, b: int) -> int:
    """Euclidean Algorithm for GCD"""
    a,b=abs(a),abs(b)
    while b!=0:
        a,b=b,a%b
    return a

def get_lcm(a:int,b:int) -> int:
    """"LCM using GCD"""
    if a==0 or b==0:
        return 0
    return abs(a*b) // get_gcd(a, b)

def is_prime(n:int) -> bool:
    """Primality test optimized up to sqrt(n)"""
    if n<=1:
        return False
    if n<=3:
        return True
    if n%2==0:
        return False
    i=3
    while i*i <=n:
        if n%i==0:
            return False
        i+=2
    return True

def get_prime_factors(n: int) -> list:
    """Prime factorization of an integer"""
    factors=[]
    n=abs(n)
    while n%2==0:
        factors.append(2)
        n//=2
    i=3
    while i*i<=n:
        while n%i==0:
            factors.append(i)
            n//=i
        i+=2
    if n>1:
        factors.append(n)
    return factors

def modular_exponentiation(base: int, exp: int, mod: int) -> int:
    """Fast Modular exponentiation"""
    if mod<=0:
        raise ValueError("Modulus must be positive")
    result=1
    base %=mod
    while exp>0:
        if exp%2==1:
            result=(result*base)%mod
        base=(base*base)%mod
        exp//=2
    return result

def modular_inverse(a: int, m:int):
    """Modular inverse using extended euclidean algorithm"""
    def extended_gcd(x, y):
        if y==0:
            return x,1,0
        gcd,x1,y1=extended_gcd(y,x%y)
        return gcd,y1,x1-(x//y)*y1
    gcd, x, _ =extended_gcd(a,m)
    if gcd!=1:
        return None
    return x%m

def sieve_of_eratosthenes(limit: int) -> list:
    """Sieve of Eratosthenes"""
    if limit<2:
        return []
    is_prime=[True]*(limit+1)
    is_prime[0]=is_prime[1]=False
    p=2
    while(p*p<=limit):
        if is_prime[p]:
            for multiple in range(p*p, limit+1,p):
                is_prime[multiple]=False
        p+=1
    return [i for i, prime in enumerate(is_prime) if prime]