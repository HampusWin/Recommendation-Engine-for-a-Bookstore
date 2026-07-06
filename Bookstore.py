class User:
    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name
        self.purchased_books = set()

    def buy_book(self, book_id):
        self.purchased_books.add(book_id)


class RecommendationEngine:
    def __init__(self):
        self.users = {}

    def add_user(self, user):
        self.users[user.user_id] = user

    def jaccard_similarity(self, user_a, user_b):
        shared_books = user_a.purchased_books.intersection(user_b.purchased_books)
        all_books = user_a.purchased_books.union(user_b.purchased_books)

        if len(all_books) == 0:
            return 0

        return len(shared_books) / len(all_books)

    def recommend_books(self, target_user_id):
        target_user = self.users[target_user_id]
        recommendations = {}

        for other_user in self.users.values():
            if other_user.user_id != target_user_id:
                similarity = self.jaccard_similarity(target_user, other_user)

                for book in other_user.purchased_books:
                    if book not in target_user.purchased_books:
                        recommendations[book] = recommendations.get(book, 0) + similarity

        return sorted(
            recommendations.items(),
            key=lambda item: item[1],
            reverse=True
        )


engine = RecommendationEngine()

user1 = User("U001", "Alice")
user2 = User("U002", "Ben")
user3 = User("U003", "Cara")

user1.buy_book("Python Basics")
user1.buy_book("Data Structures")

user2.buy_book("Python Basics")
user2.buy_book("Algorithms")
user2.buy_book("Machine Learning")

user3.buy_book("Data Structures")
user3.buy_book("Algorithms")
user3.buy_book("Databases")

engine.add_user(user1)
engine.add_user(user2)
engine.add_user(user3)

recommendations = engine.recommend_books("U001")

print("\nBook Recommendations for Alice:")
for book, score in recommendations:
    print(book, "| Score:", round(score, 2))