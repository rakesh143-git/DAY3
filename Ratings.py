ratings = [5,4,3,5,2,4,5,3,1,4]
print(len(ratings))

average=sum(ratings) / len(ratings)
print("Average ratings:",average)

five_star_ratings = ratings.count(5)
print(five_star_ratings)

below_average_count = 0
for rating in ratings:
    if rating<average:
        below_average_count+=1

print("no of ratings below average :",below_average_count)

desending_order = sorted(ratings,reverse = True)
print("ratings in desending order:",desending_order)
