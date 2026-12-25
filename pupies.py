import numpy as np
np.random.seed(42)

puppies = np.array([1,0,1,0,1,0,1,0,1,0,1,0,0,0,1,1,1,0,0,0,1,1,0,0,])
print("mean:",puppies.mean())
print("standard deviation:",puppies.std())
print("variance:",puppies.var())

sample_props = []
for i in range(1000):
    sample = np.random.choice(puppies, 5, replace=True)
    sample_props.append(sample.mean())

    print("\nsa,ple size 5")
    print("mean of sample proportions:",(sample_props))
    print("standard deviation of sample proportions:", np.std(sample_props))

twenty_props = []
for i in range(1000):
    sample = np.random.choice(puppies, 20, replace=True)

    twenty_props.append(sample.mean())
twenty_props = np.array(twenty_props)
print("\nsample size 20")
print("mean of sample proportions:",twenty_props.mean())
print("standard deviation of sample proportions:",twenty_props.std())

print("variance of sample proportions:",twenty_props.var())