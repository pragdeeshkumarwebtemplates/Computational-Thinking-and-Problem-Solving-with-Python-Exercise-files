f1 = open("reviews.txt", "r")
f2 = open("sentiment_report.txt", "w")
lines = f1.readlines()
pk = ["excellent", "good", "great", "fast", "easy", "happy"]
nk = ["bad", "poor", "slow", "expensive", "disappointing", "worst"]
pos_reviews_count = 0
neg_reviews_count = 0
neu_reviews_count = 0
report_lines = []
for line in lines:
    review = line.strip()
    if not review:
        continue
    review_lower = review.lower()
    pos_count = 0
    neg_count = 0
    for p in pk:
        pos_count += review_lower.count(p)  
    for n in nk:
        neg_count += review_lower.count(n)  
    if pos_count > neg_count:
        sentiment = "Positive"
        pos_reviews_count += 1
    elif neg_count > pos_count:
        sentiment = "Negative"
        neg_reviews_count += 1
    else:
        sentiment = "Neutral"
        neu_reviews_count += 1
    result_str = f"Review: {review} | Classification: {sentiment}\n"
    print(result_str.strip())
    report_lines.append(result_str)
f2.writelines(report_lines)
f2.write("\n--- Category Summary ---\n")
f2.write(f"Total Positive Reviews: {pos_reviews_count}\n")
f2.write(f"Total Negative Reviews: {neg_reviews_count}\n")
f2.write(f"Total Neutral Reviews: {neu_reviews_count}\n")
f1.close()
f2.close()
