import csv

# Load dataset
def load_data(filename):
    with open(filename, 'r') as file:
        reader = csv.reader(file)
        headers = next(reader)
        data = list(reader)
    return headers, data

# ---------------- FIND-S ----------------
def find_s(headers, data):
    num_attr = len(headers) - 1
    hypothesis = ['0'] * num_attr

    print("Find-S Steps:\n")

    for row in data:
        if row[-1] == "Yes":
            if hypothesis == ['0'] * num_attr:
                hypothesis = row[:-1]
            else:
                for i in range(num_attr):
                    if hypothesis[i] != row[i]:
                        hypothesis[i] = '?'
            print("Updated Hypothesis:", hypothesis)

    return hypothesis

# ---------------- CANDIDATE ELIMINATION ----------------
def candidate_elimination(headers, data):
    num_attr = len(headers) - 1
    S = ['0'] * num_attr
    G = [['?'] * num_attr]

    def is_consistent(h, x):
        for i in range(len(h)):
            if h[i] != '?' and h[i] != x[i]:
                return False
        return True

    print("\nCandidate Elimination Steps:\n")

    for row in data:
        print("Example:", row)

        if row[-1] == "Yes":
            # Update S
            if S == ['0'] * num_attr:
                S = row[:-1]
            else:
                for i in range(num_attr):
                    if S[i] != row[i]:
                        S[i] = '?'

            # Remove inconsistent G
            G = [g for g in G if is_consistent(g, row)]

        else:
            new_G = []
            for g in G:
                if is_consistent(g, row):
                    for i in range(num_attr):
                        if g[i] == '?' and S[i] != row[i]:
                            new_h = g.copy()
                            new_h[i] = S[i]
                            new_G.append(new_h)
            G = new_G

        print("S:", S)
        print("G:", G)
        print("------")

    return S, G

# ---------------- MAIN ----------------
if __name__ == "__main__":
    headers, data = load_data("restaurant_dataset.csv")

    print("Dataset Loaded Successfully!\n")

    # Find-S
    fs = find_s(headers, data)
    print("\nFinal Hypothesis (Find-S):", fs)

    # Candidate Elimination
    S, G = candidate_elimination(headers, data)

    print("\nFinal Specific Hypothesis (S):", S)

    print("\nFinal General Hypothesis (G):")
    for g in G:
        print(g)