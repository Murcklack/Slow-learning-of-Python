import algorithms as alg

if __name__ == "__main__":
    assert alg.reverse_number(0) == 0
    assert alg.reverse_number(1234) == 4321
    assert alg.reverse_number(1000000000000000000000000) == 1
    assert alg.reverse_number(1200) == 21
    
    
    assert alg.gcd(48, 18) == 6
    assert alg.gcd(10, 0) == 10
    assert alg.gcd(0, 7) == 7
    
    assert alg.is_prime(17) is True
    assert alg.is_prime(2) is True
    assert alg.is_prime(-3) is False
    assert alg.is_prime(0) is False
    assert alg.is_prime(1) is False
    
    assert alg.fibonacci(6) == 8
    assert alg.fibonacci(0) == 0
    assert alg.fibonacci(1) == 1
    
    
    assert alg.max_increasing_len([1, 3, 5, 2, 4]) == 3
    assert alg.max_increasing_len([]) == 0
    assert alg.max_increasing_len([5,4,3,2,1]) == 1
    
    
    assert abs(alg.sqrt_newton(25, 1e-6) - 5.0) <= 1e-6
    assert abs(alg.sqrt_newton(0)) == 0
    
    assert alg.second_max([10, 20, 4, 45, 99]) == 45
    
    assert alg.count_primes_up_to(10) == 4
    print("Все базовые проверки пройдены успешно!")
