import random

#Class representing a book in the bookstore
class Book:
    # Creates a new book with a unique ID and title
    def __init__(self, book_id, title):
        self.book_id = book_id
        self.title = title


#Class representing a bookstore user
class User:
    # Creates a new user with a unique ID and name
    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name

        #A set is used so the same book cannot be added twice
        self.purchased_books = set()

    #Adds a book ID to the user's purchased books
    def buy_book(self, book_id):
        self.purchased_books.add(book_id)


# Class that manages users, books, and recommendations
class RecommendationEngine:
    # Creates dictionaries to store users and books
    def __init__(self):
        # Dictionary allows quick lookup of users by user ID
        self.users = {}

        # Dictionary allows quick lookup of books by book ID
        self.books = {}

    #Adds a user to the system
    def add_user(self, user):
        self.users[user.user_id] = user

    #Adds a book to the system
    def add_book(self, book):
        self.books[book.book_id] = book

    #Calculates similarity between two users using Jaccard similarity
    def jaccard_similarity(self, user_a, user_b):
        # Books both users have purchased
        shared_books = user_a.purchased_books.intersection(user_b.purchased_books)

        #All unique books purchased by either user
        all_books = user_a.purchased_books.union(user_b.purchased_books)

        #Avoid division by zero if both users have no books
        if len(all_books) == 0:
            return 0

        #Jaccard similarity = shared books / total unique books
        return len(shared_books) / len(all_books)

    #Recommends books for a target user based on similar users
    def recommend_books(self, target_user_id):
        #Finds the target user using their ID
        target_user = self.users[target_user_id]

        #Dictionary stores recommended book IDs and their scores
        recommendations = {}

        #Compare the target user with every other user
        for other_user in self.users.values():
            if other_user.user_id != target_user_id:
                #Calculate how similar the two users are
                similarity = self.jaccard_similarity(target_user, other_user)

                #Look at books purchased by the other user
                for book_id in other_user.purchased_books:
                    # Only recommend books the target user has not already bought
                    if book_id not in target_user.purchased_books:
                        # Add the similarity score to the recommendation score
                        recommendations[book_id] = recommendations.get(book_id, 0) + similarity

        #Sort recommendations from highest score to lowest score
        return sorted(
            recommendations.items(),
            key=lambda item: item[1],
            reverse=True
        )


#Create the recommendation engine
engine = RecommendationEngine()

#Create Haruki Murakami book objects
book1 = Book("B001", "Norwegian Wood")
book2 = Book("B002", "Kafka on the Shore")
book3 = Book("B003", "The Wind-Up Bird Chronicle")
book4 = Book("B004", "1Q84")
book5 = Book("B005", "Sputnik Sweetheart")
book6 = Book("B006", "A Wild Sheep Chase")

#Add books to the engine
engine.add_book(book1)
engine.add_book(book2)
engine.add_book(book3)
engine.add_book(book4)
engine.add_book(book5)
engine.add_book(book6)

#Create users
user1 = User("U001", "Avreet")
user2 = User("U002", "Udan")
user3 = User("U003", "Ocean")
user4 = User("U004", "Charles")
user5 = User("U005", "Seb") 

#Add book purchases for each user
user1.buy_book("B001")  #Norwegian Wood
user1.buy_book("B002")  #Kafka on the Shore

user2.buy_book("B001")  #Norwegian Wood
user2.buy_book("B003")  #The Wind-Up Bird Chronicle
user2.buy_book("B004")  #1Q84

user3.buy_book("B002")  #Kafka on the Shore
user3.buy_book("B003")  #The Wind-Up Bird Chronicle
user3.buy_book("B005")  #Sputnik Sweetheart

user4.buy_book("B001")  #Norwegian Wood
user4.buy_book("B002")  #Kafka on the Shore
user4.buy_book("B006")  #A Wild Sheep Chase

user5.buy_book("B003")  #The Wind-Up Bird Chronicle
user5.buy_book("B005")  #Sputnik Sweetheart
user5.buy_book("B006")  #A Wild Sheep Chase

#Add users to the engine
engine.add_user(user1)
engine.add_user(user2)
engine.add_user(user3)
engine.add_user(user4)
engine.add_user(user5)

#Randomly choose one user to receive recommendations
target_user = random.choice(list(engine.users.values()))

#Generate recommendations for the randomly selected user
recommendations = engine.recommend_books(target_user.user_id)

#Display recommendations for the selected user
print("\nBook Recommendations for", target_user.name + ":")

#Loop through each recommendation and display the book title and score
for book_id, score in recommendations:
    print(engine.books[book_id].title, "| Score:", round(score, 2))