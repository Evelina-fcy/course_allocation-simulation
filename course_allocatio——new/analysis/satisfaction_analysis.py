import matplotlib.pyplot as plt
import statistics

def analyze_satisfaction(students, title="Satisfaction Distribution"):
    scores = [s.satisfaction for s in students]

    print("Satisfaction statistics:")
    print("Mean:", round(statistics.mean(scores), 2))
    print("Median:", statistics.median(scores))
    print("Min:", min(scores))
    print("Max:", max(scores))

    plt.figure()
    plt.hist(scores, bins=20)
    plt.xlabel("Student Satisfaction Score")
    plt.ylabel("Number of Students")
    plt.title(title)
    plt.show()
