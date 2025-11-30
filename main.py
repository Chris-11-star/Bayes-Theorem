def find_prob(a,b):
    if a==1:
        prob_a=0.2
        
        if b==1:
            prob_bga=0.85
        elif b==2:
            prob_bga=0.15
        else:
            print("Invalid choice")
        prob_a_and_b=prob_a*prob_bga
        print("Prob of b given that a is:",prob_bga)
        print("Prob of a and b is",prob_a_and_b)
    elif a==2:
        prob_a=0.8
        if b==1:
            prob_bga=0.02
        elif b==2:
            prob_bga=0.98
        else:
            print("Invalid choice")
        prob_a_and_b=prob_a*prob_bga
        print("Prob of b given that a is:",prob_bga)
        print("Prob of a and b is:",prob_a_and_b)
    else:
        print("Invalid choice")

a=int(input("person has strep throut or not\1.yes\n2.no: "))
b=int(input("test is positive or negative\1.positive\n2.negative"))
print("probabilities are:")
find_prob(a,b)