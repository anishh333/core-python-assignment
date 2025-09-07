def positive_feedback_percentage(ratings):
    if not ratings:
        return "No ratings available"

    positive = sum(1 for r in ratings if r >= 4)
    percentage = (positive / len(ratings)) * 100
    return round(percentage, 2)


if __name__ == "__main__":
    ratings = list(map(int, input("Enter ratings (space separated, 1-5): ").split()))
    percentage = positive_feedback_percentage(ratings)
    print(f"Positive Feedback: {percentage}%")
